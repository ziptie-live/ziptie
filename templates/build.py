"""
Template builder: a COMP tagged `corepars` whose custom pars Core publishes as user.<comp>.<Par> (ARCHITECTURE §3.5,
docs/dev/WORKING.md §6 "Make a network controllable", GUIDE §3). Reproducible: templates/corepars_template.tox is a saved result of this.

    exec(open(project.folder + '/templates/build.py').read()); build(op('/project1'))   # -> /project1/corepars_template
    export(op('/project1/corepars_template'))                                           # -> templates/corepars_template.tox

corepars_template      baseCOMP, tag corepars. Page Controls = one par of every published kind; page Setup = not published.
  README               what to do with it (copy, rename, add pars)
  pars -> flash        Parameter CHOP (Flash pulse) -> Trigger CHOP (the pulse as a 0.3 s envelope)
  ramp -> look -> tint -> out1   pattern (Shape, Bars, Speed) -> Invert -> Color x (1 + Flash) x (1 - Hold)
Every inner op reads the pars by expression (dashed lines in the network); the pars themselves stay Constant
(a par in expression / export / bind mode is not published).
"""
import os

NAME = 'corepars_template'
REL = 'templates/corepars_template.tox'
README = """corepars_template: a network Core can control (tag corepars), no Python.

1. Copy this COMP next to your other COMPs (or into a scene / module) and RENAME it:
   its name is the id prefix: user.<name>.<Par>.
2. Add your own pars on page Controls (Customize Component). Give every Float a slider range
   (normMin / normMax): that is the fader range. Toggle = 0..1, Menu = 0..n-1.
   Pulse = a press action, Momentary = a hold action.
3. Read them inside with expressions: parent().par.Speed (keep the pars themselves Constant:
   a par with an expression / export / bind is not published, Core lists it in core/problems).
4. Pars on a page named Setup... are not published (resolution, file paths, anything not for the show).
5. Look: core/targets, core/actions (ids user.<name>.<Par>), core/problems (skipped pars, name clashes).
   MIDI window -> Learn -> pick it. Textport: op.Core.Do('user.<name>.Flash').
Reach: under Core par Userroots (default: Core's container), at most 3 levels deep.
"""


def _mk(parent, typ, name, x, y, comment='', **pars):
	o = parent.op(name) or parent.create(typ, name)
	o.nodeX, o.nodeY, o.viewer = x, y, True
	if comment:
		o.comment = comment
	for k, v in pars.items():
		setattr(o.par, k, v)
	return o


def _page(comp, name):
	return next((p for p in comp.customPages if p.name == name), None) or comp.appendCustomPage(name)


def _pars(T):
	c = _page(T, 'Controls')
	if getattr(T.par, 'Speed', None) is None:
		p = c.appendFloat('Speed', label='Speed')[0]
		p.default = p.val = 0.2
		p.normMin, p.normMax = 0.0, 2.0                       # slider range = the fader range Core publishes
		p = c.appendInt('Bars', label='Bars')[0]
		p.default = p.val = 4
		p.min, p.clampMin = 1, True
		p.normMin, p.normMax = 1, 16
		c.appendToggle('Invert', label='Invert')
		p = c.appendMenu('Shape', label='Shape')[0]
		p.menuNames = ['vertical', 'horizontal', 'radial', 'circular']      # = the Ramp TOP's type names
		p.menuLabels = ['Stripes', 'Bars', 'Rays', 'Rings']
		p.default = p.val = 'vertical'
		for q, v in zip(c.appendRGB('Color', label='Color'), (1.0, 0.5, 0.1)):
			q.default = q.val = v
		c.appendPulse('Flash', label='Flash')
		c.appendMomentary('Hold', label='Black (hold)')
	s = _page(T, 'Setup')
	if getattr(T.par, 'Setupres', None) is None:
		p = s.appendInt('Setupres', label='Resolution')[0]
		p.default = p.val = 512
		p.normMin, p.normMax = 64, 2048


def build(parent, name=NAME):
	T = parent.op(name) or parent.create(baseCOMP, name)
	T.viewer = True
	T.comment = 'Template: tag corepars -> custom pars = Core targets / actions user.<name>.<Par> (README inside)'
	T.tags.add('corepars')
	_pars(T)
	d = _mk(T, textDAT, 'README', -400, 200, 'How to use this template')
	d.text = README
	pc = _mk(T, parameterCHOP, 'pars', -400, 0, 'Reads the parent Flash pulse (1 for one frame)',
			 ops='..', parameters='Flash', custom=True, builtin=False)
	fl = _mk(T, triggerCHOP, 'flash', -200, 0, 'Flash pulse -> 0.3 s decay envelope',
			 attack=0, peak=1, decay=0.3, sustain=0, release=0)
	fl.inputConnectors[0].connect(pc)
	r = _mk(T, rampTOP, 'ramp', -400, -200, 'Pattern: Shape (type), Bars (period), Speed (phase)',
			outputresolution='custom', extendleft='repeat')
	r.par.type.expr = 'parent().par.Shape'
	r.par.period.expr = '1 / max(1, parent().par.Bars)'
	r.par.phase.expr = 'absTime.seconds * parent().par.Speed'
	r.par.resolutionw.expr = r.par.resolutionh.expr = 'parent().par.Setupres'
	lk = _mk(T, levelTOP, 'look', -200, -200, 'Invert toggle')
	lk.par.invert.expr = 'parent().par.Invert'
	lk.inputConnectors[0].connect(r)
	tn = _mk(T, levelTOP, 'tint', 0, -200, 'Color x (1 + 2 Flash) x (1 - Hold)')
	tn.inputConnectors[0].connect(lk)
	for ch in 'rgb':                                     # per-channel high = the Color par (black stays black)
		getattr(tn.par, 'high' + ch).expr = 'parent().par.Color' + ch
	tn.par.brightness1.expr = "(1 + 2 * op('flash')['Flash']) * (1 - parent().par.Hold)"
	o = _mk(T, outTOP, 'out1', 200, -200, 'The picture (what AV / a panel shows)')
	o.inputConnectors[0].connect(tn)
	return T


def export(T, rel=REL):
	T.save(os.path.join(project.folder, rel))
	return rel
