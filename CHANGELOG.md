# Changelog

Newest first. One section per release (`## x.y.z — date`), the same number as the file `VERSION` and the git tag
`vx.y.z`. MAJOR = a buyer must do something by hand, MINOR = new features or a format bump, PATCH = fixes only.
Lines a user can read: Added / Changed / Fixed / **Formats** (show file, MIDI map: say when a format version moved;
old files upgrade by themselves, newer ones are refused). An undated section (`— unreleased`) is not on the site yet.
How to release: `docs/dev/WORKING.md` §7. (Versions before 1.0.0 were development builds: `git log`.)

## 1.0.0 — 2026-12-09 (first release: the AV pack)
- **Added**: **ziptie AV** = Core + AV + MIDI for TouchDesigner 2025 (macOS and Windows). Live visuals improvised
  from MIDI: scenes and effects are TouchDesigner networks you see and edit live, mixed in preview / program with
  T-bar, AUTO, CUT, master and fade to black.
- **Added**: install = drag `core/core.tox` into any project: Core finds its folder and adds the parts your licence
  includes (Setup › Show › Parts). **Add demo content** puts 2 scenes and 2 effects in your folders.
- **Added**: three screens. **PERFORM** (what you play: program, next scene / effect, T-bars, output, banks,
  parameters, MIDI links), **MIDI** (your controllers drawn with their real LED colours; Browse → To link with Learn on
  every line; every controller's links; pages and saved maps) and **SETUP** (Visuals, Controllers, Outputs, Show),
  each layout editable with Reset
  screen and your own layouts. Top bar: tempo (BPM, Tap), a **set clock** to follow your set (start / pause,
  restart), ON AIR, Blackout, Panic (hold), Lock (hold to unlock). Right-click the top bar or the status bar to choose
  its entries and, while that popup is open, drag them where you want them.
- **Added**: **Look**: themes, UI size and two accent colours: Accent 1 for the interface and PROGRAM, Accent 2 for
  PREVIEW (12 colours or your own). **Look › Cook times**: each scene / effect tile on the playing screens shows what it
  costs per frame (ms, the bigger of CPU and GPU), so you see which one drops your frame rate.
- **Added**: the status bar (FPS, load, power, MIDI…) keeps its place: values never slide it; an entry turns amber /
  red when it needs you. The UI window follows you between screens (Retina and not) and keeps clicks where you see them;
  More › **Close window** (or Core's Close window) closes it, fullscreen included.
- **Added**: MIDI mapping while building and while playing: default maps per controller, Learn (MIDI map mode, Learn from TD, the
  MIDI screen), an editor with range / curve / pickup / LED, conflicts and undo. Pickup, jump guard and Lock keep a show safe. Novation Launch
  Control XL and Akai APC mini included; make or import any other controller in Setup › Controllers (27 models from
  the open-audiovisual library, LED assistant), or bring your own controller COMP (`templates/controller`).
  Click a mapped control in MIDI links: its parameter, scene or effect lights up where it lives. Controllers can be
  unplugged and plugged back in during a show; the MIDI screen says when one is missing.
- **Added**: your computer keyboard as a controller (switch it on on the MIDI screen, load its Default map): Space GO,
  Enter CUT, arrows previous / next scene, E effect GO, B fade to black, F freeze, 1-8 cue scenes / effects. It does
  nothing while you type in a field.
- **Added**: Core's output **out_program**: the program for your projector / LED wall window; output 3 **out_ui**
  = the whole interface as a picture (record your own tutorials / streams). Scenes on AV's two
  buses arrive by wire (scenes folder → AV), so the network shows what plays.
- **Added**: Core's page **Live** and CHOP output **out_live** (beats, beat / bar phase, LFOs, ramps, pulses,
  randoms): the tempo for your own networks.
- **Added**: your work lives next to ziptie's parts, in the folders they create (`scenes`, `effects`, `modules`,
  `controllers`), and in ONE folder of yours inside the ziptie folder, `user/`: each project's show
  (`user/shows/<project>`: MIDI maps, layouts, snapshots, show files), your defaults, your fixture library and the
  controllers you made. ziptie's own parts are locked.
- **Added**: updates reach every project: put the new ziptie folder where the old one was (keep your `user/`), and each
  project loads the new version the next time it opens, with your settings kept.
- **Added**: Setup › **Defaults**: what a new project starts with (screen layouts & pages, a MIDI map per controller):
  Save this project's as yours, Load, or Load factory (yours is kept).
- **Added**: More › **Pages…**: every page in the top bar or in Setup, renamed, reordered, or your own new pages.
- **Added**: Setup › Show › **Import from…**: pick one of your shows and tick what to bring (layouts & pages, MIDI
  maps, cue list, show files), each marked same / different / new.
- **Added**: MIDI maps: one map in use per controller; Default is read-only (a change makes your own Map N); your
  maps keep every change at once, switching loses nothing.
- **Added**: a controller you make is saved in `user/controllers` too and is in MIDI's **+ Add** menu in every
  project (its maps stay per project / your default).
- **Added**: AV mixes at the size of what plays (your scenes / effects): no resolution setting.
- **Added**: licence by key (Polar): Setup › Show › License: Activate, Check now, Deactivate this computer; 2
  computers per licence, 30 days offline, checked at project start, never during a show. Free 14-day trial key:
  watermark, program at most 1280×720, show files and snapshots not saved.
- **Added**: More › Report a problem… makes one zip (logs, errors, setup) for you to email; nothing is sent by the app.
- **Added**: Setup › Show: show files (save / load every part's state by name), crash-recovery autosave (a switch,
  on by default), the parts in your project, your licence and how long it gets updates (1 year from purchase).
- **Formats**: show file 3, MIDI map 2 (one map per controller, up to 8 named pages).
- **Added**: MIDI learn: the move that links a control now drives its parameter at once. The value follows the way
  you move, scaled so knob and value meet at the latest at the end you turn toward: no jump, and no more turning back
  through the old value before anything happens. From there it follows 1:1 (pickup everywhere else is unchanged).
- **Added**: MIDI learn: the "driven by" badge shows a new link at once.
- **Added**: guide: how to use the ziptie window and TouchDesigner's editor on one screen (separate desktop on macOS).
