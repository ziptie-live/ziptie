"""
System stats sampler — runs as a SEPARATE process (TD's bundled python), never inside TD.

Started by telemetry.py with:  python sampler.py <out.json> <td_pid>
About once a second it writes <out.json> atomically:
    {"t", "cpu", "mem_used", "mem_total", [gpu_device, gpu_renderer, gpu_tiler] | [gpu]}
It exits on its own as soon as the TouchDesigner process is gone, or when TD's heartbeat (<out.json>.alive, touched
every second by telemetry.py) is older than HEARTBEAT s: a check that does not depend on the pid (reused, elevated).
It runs from the temp folder (chdir): a running process locks its working folder on Windows.

Platforms (standard library only):
  macOS    cpu: iostat -w 1 (also paces the loop) · gpu: ioreg IOAccelerator · memory: vm_stat + sysctl
  Windows  cpu: GetSystemTimes · memory: GlobalMemoryStatusEx (ctypes) · gpu: nvidia-smi when installed
  Linux    cpu: /proc/stat · memory: /proc/meminfo · gpu: nvidia-smi when installed
"""
import json
import os
import re
import subprocess
import sys
import time

OUT = sys.argv[1]
TD_PID = int(sys.argv[2])
ALIVE = OUT + '.alive'
HEARTBEAT = 10.0
T0 = time.time()
try:
	os.chdir(os.path.dirname(os.path.abspath(OUT)) or os.sep)
except OSError:
	pass
os.makedirs(os.path.dirname(OUT), exist_ok=True)
WIN = sys.platform.startswith('win')
MAC = sys.platform == 'darwin'
NOWIN = 0x08000000 if WIN else 0                    # CREATE_NO_WINDOW: no console flashing for helpers


def td_alive():
	"""Is TouchDesigner still running? Its heartbeat file first (stale or missing after the first HEARTBEAT s = gone),
	then its pid. (os.kill(pid, 0) would TERMINATE it on Windows: never use it there.)"""
	try:
		if time.time() - os.path.getmtime(ALIVE) > HEARTBEAT:
			return False
	except OSError:
		if time.time() - T0 > HEARTBEAT:
			return False
	if WIN:
		import ctypes
		k = ctypes.windll.kernel32
		h = k.OpenProcess(0x1000, False, TD_PID)     # PROCESS_QUERY_LIMITED_INFORMATION
		if not h:
			return False
		code = ctypes.c_ulong()
		ok = k.GetExitCodeProcess(h, ctypes.byref(code))
		k.CloseHandle(h)
		return bool(ok) and code.value == 259         # STILL_ACTIVE
	try:
		os.kill(TD_PID, 0)
		return True
	except OSError:
		return False


def write(d):
	d['t'] = time.time()
	tmp = OUT + '.tmp'
	with open(tmp, 'w', encoding='utf-8') as f:
		json.dump(d, f)
	os.replace(tmp, OUT)


def nvidia():
	try:
		out = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader,nounits'],
							 capture_output=True, text=True, timeout=2, creationflags=NOWIN).stdout
		return {'gpu': int(out.split()[0])}
	except Exception:
		return {}


# ------------------------------------------------------------------ macOS
RE_GPU = re.compile(r'"(Device|Renderer|Tiler) Utilization %"=(\d+)')
RE_PAGE = re.compile(r'page size of (\d+) bytes')
RE_VM = re.compile(r'^(Pages active|Pages wired down|Pages occupied by compressor):\s+(\d+)', re.M)


def mac_main():
	try:
		total = int(subprocess.check_output(['sysctl', '-n', 'hw.memsize'], text=True).strip())
	except Exception:
		total = 0

	def gpu():
		try:
			out = subprocess.run(['ioreg', '-r', '-d', '1', '-w', '0', '-c', 'IOAccelerator'],
								 capture_output=True, text=True, timeout=2).stdout
			return {'gpu_' + k.lower(): int(v) for k, v in RE_GPU.findall(out)}
		except Exception:
			return {}

	def mem():
		try:
			out = subprocess.run(['vm_stat'], capture_output=True, text=True, timeout=2).stdout
			page = int(RE_PAGE.search(out).group(1))
			pages = sum(int(v) for _, v in RE_VM.findall(out))  # app (active) + wired + compressed
			return {'mem_used': pages * page, 'mem_total': total}
		except Exception:
			return {'mem_total': total}

	ios = subprocess.Popen(['iostat', '-n', '0', '-w', '1'], stdout=subprocess.PIPE, text=True, bufsize=1)
	first = True
	try:
		for line in ios.stdout:
			if not td_alive():
				break
			parts = line.split()
			if len(parts) < 3 or not parts[0].isdigit():
				continue  # header lines
			if first:  # first sample is the since-boot average
				first = False
				continue
			d = {'cpu': float(parts[0]) + float(parts[1])}
			d.update(gpu())
			d.update(mem())
			write(d)
	finally:
		ios.kill()


# ------------------------------------------------------------------ Windows
def win_main():
	import ctypes

	class FT(ctypes.Structure):
		_fields_ = [('lo', ctypes.c_ulong), ('hi', ctypes.c_ulong)]

	class MEM(ctypes.Structure):
		_fields_ = [('len', ctypes.c_ulong), ('load', ctypes.c_ulong), ('total', ctypes.c_ulonglong),
					('avail', ctypes.c_ulonglong), ('tpage', ctypes.c_ulonglong), ('apage', ctypes.c_ulonglong),
					('tvirt', ctypes.c_ulonglong), ('avirt', ctypes.c_ulonglong), ('aext', ctypes.c_ulonglong)]

	k = ctypes.windll.kernel32
	v = lambda f: (f.hi << 32) | f.lo

	def times():
		i, kk, u = FT(), FT(), FT()
		k.GetSystemTimes(ctypes.byref(i), ctypes.byref(kk), ctypes.byref(u))
		return v(i), v(kk) + v(u)                   # kernel time includes idle

	prev = times()
	while td_alive():
		time.sleep(1.0)
		cur = times()
		idle, busy = cur[0] - prev[0], cur[1] - prev[1]
		prev = cur
		m = MEM()
		m.len = ctypes.sizeof(MEM)
		k.GlobalMemoryStatusEx(ctypes.byref(m))
		d = {'cpu': max(0.0, min(100.0, 100.0 * (busy - idle) / busy)) if busy > 0 else 0.0,
			 'mem_used': m.total - m.avail, 'mem_total': m.total}
		d.update(nvidia())
		write(d)


# ------------------------------------------------------------------ Linux
def linux_main():
	def stat():
		with open('/proc/stat') as f:
			p = [int(x) for x in f.readline().split()[1:]]
		return p[3] + (p[4] if len(p) > 4 else 0), sum(p)

	def mem():
		d = {}
		with open('/proc/meminfo') as f:
			for line in f:
				k, val = line.split(':', 1)
				d[k] = int(val.split()[0]) * 1024
		return {'mem_used': d.get('MemTotal', 0) - d.get('MemAvailable', 0), 'mem_total': d.get('MemTotal', 0)}

	prev = stat()
	while td_alive():
		time.sleep(1.0)
		cur = stat()
		idle, total = cur[0] - prev[0], cur[1] - prev[1]
		prev = cur
		d = {'cpu': 100.0 * (total - idle) / total if total else 0.0}
		d.update(mem())
		d.update(nvidia())
		write(d)


if __name__ == '__main__':
	try:
		(mac_main if MAC else win_main if WIN else linux_main)()
	finally:
		for f in (OUT, OUT + '.tmp', ALIVE, OUT + '.pid'):        # leave nothing behind in the temp folder
			try:
				os.remove(f)
			except OSError:
				pass
