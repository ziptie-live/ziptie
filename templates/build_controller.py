"""
Template builder: YOUR controller COMP (STATUS §4 L2, ARCHITECTURE §7, GUIDE "Your own controller"). Reproducible:
templates/controller.tox is a saved result of this.

    exec(open(project.folder + '/templates/build_controller.py').read()); build(op('/project1'))   # -> /project1/controller
    export(op('/project1/controller'))                                                             # -> templates/controller.tox

controller             baseCOMP. Drop it into the `controllers` folder next to MIDI (MIDI par Controllersop) and rename it.
  README               the contract (below)
  stand_in             Constant CHOP: 4 test controls (knob1 knob2 fader1 b1): move them by hand, no hardware needed
  midi_in              MIDI In CHOP (raw: ch1c7, ch1n36 ...): pick your device in its Device ID, then Active on
  rename               your names for the raw channels (renamefrom / renameto)
  source               Switch CHOP: 0 = stand_in, 1 = your MIDI (rename)
  out1                 Out CHOP = THE contract: one channel per control, 0..1 (buttons: > 0 = pressed)
  leds                 Table: MIDI writes the LED colour of every control with an LED (control red green value)
  leds_chop            DAT to CHOP of it: one channel per control (value 0..1), ready for a MIDI Out / DMX / anything
No Python inside: everything is nodes you can follow.
"""
import os

NAME = 'controller'
REL = 'templates/controller.tox'
README = """controller: your own MIDI controller (or any CHOP) for ziptie's MIDI part.

1. Drop this COMP into the `controllers` folder next to MIDI (the folder MIDI's par Controllersop names)
   and RENAME it: the controller is called after the COMP (id comp_<name>).
2. out1 = the contract: ONE CHANNEL PER CONTROL, values 0..1. Channel names = control names
   (b1 / btn1 / pad1 / key1 = a button, f1 / fader1 / s1 = a fader, anything else a knob; the editor can change it).
   Feed it from anything: midi_in (pick your device's Device ID, turn Active on, name the channels in rename, set
   source.index to 1), an OSC In CHOP, a Keyboard In CHOP, a Panel CHOP ... stand_in moves it by hand.
3. MIDI lists it in Setup > Controllers (tag "your COMP"): open it to set names, kinds, the drawing and which
   controls have an LED, then Save: the profile goes INTO this COMP (a text DAT `profile`, JSON), so it
   travels with the COMP (.tox). Then Add it to the project and switch it ON in the MIDI window, and map it like
   any controller (Learn, default maps, pages).
4. LEDs (optional): keep the table `leds`. MIDI writes one row per control with an LED:
   control  red  green  value   (red / green 0..3 = the palette colour, blinking done for you; value 0..1).
   leds_chop turns it into channels: send them with a MIDI Out CHOP, DMX, OSC ... Delete `leds` = no LEDs.
Renaming the COMP = a new controller (its maps stay in the show folder under the old id).
"""


def _mk(parent, typ, name, x, y, comment='', **pars):
	o = parent.op(name) or parent.create(typ, name)
	o.nodeX, o.nodeY, o.viewer = x, y, True
	if comment:
		o.comment = comment
	for k, v in pars.items():
		setattr(o.par, k, v)
	return o


def build(parent, name=NAME):
	T = parent.op(name) or parent.create(baseCOMP, name)
	T.viewer = True
	T.color = (0.25, 0.4, 0.55)
	T.comment = 'Your controller for MIDI: out1 = one channel per control (README inside). Put it in the controllers folder.'
	rd = _mk(T, textDAT, 'README', -600, 300, 'the contract')
	rd.text = README
	st = _mk(T, constantCHOP, 'stand_in', -600, 0, 'test controls: move them by hand (no hardware needed)')
	for i, n in enumerate(('knob1', 'knob2', 'fader1', 'b1')):
		st.par['const%dname' % i] = n
	mi = _mk(T, midiinCHOP, 'midi_in', -600, -200, 'raw MIDI: pick your device (Device ID), then name the channels in rename')
	mi.par.id = ''                                       # no device yet
	mi.par.active = False                                # off until you pick it (else: 'Could not open the MIDI interface')
	rn = _mk(T, renameCHOP, 'rename', -400, -200, 'raw channel -> your control name (ch1c7 -> knob1 ...)')
	rn.par.renamefrom, rn.par.renameto = 'ch1c1 ch1c2 ch1c3 ch1n36', 'knob1 knob2 fader1 b1'
	rn.inputConnectors[0].connect(mi)
	sw = _mk(T, switchCHOP, 'source', -200, 0, '0 = stand_in, 1 = your MIDI')
	sw.inputConnectors[0].connect(st)
	sw.inputConnectors[1].connect(rn)
	o = _mk(T, outCHOP, 'out1', 0, 0, 'THE contract: one channel per control, 0..1 (MIDI reads it)')
	o.inputConnectors[0].connect(sw)
	lt = _mk(T, tableDAT, 'leds', -600, -450, 'MIDI writes it: control red green value (one row per control with an LED)')
	lt.clear()
	lt.appendRow(['control', 'red', 'green', 'value'])
	lc = _mk(T, dattoCHOP, 'leds_chop', -400, -450, 'LED values as channels (0..1): send them on (MIDI Out, DMX ...)')
	lc.par.dat = 'leds'
	lc.par.output = 'chanperrow'                     # one channel per control row
	lc.par.extractcols, lc.par.colnames = 'byname', 'control value'
	lc.par.firstrow, lc.par.firstcolumn = 'names', 'names'
	return T


def export(T):
	path = os.path.join(project.folder, *REL.split('/'))     # noqa: F821
	T.save(path)
	return path
