# ziptie — user guide

ziptie turns a TouchDesigner project into a show you play live: scenes and effects on a preview / program pair, a
control page in TouchDesigner's own window or any browser, and any MIDI controller mapped in seconds. Your content
stays TouchDesigner networks you can open and change while you play.

This release ships the **AV pack**: Core + AV (visuals) + MIDI (controllers). Lights (fixtures, looks, DMX) comes
later as its own pack.

## 0. Install and start a project
**What you need**: TouchDesigner 2025 (macOS or Windows), a ziptie licence key or a free trial key.

**Get the files** (once per computer):
1. After the purchase (or the free trial) open the order email and press **Access purchase**: that is your Polar
   customer portal. Your licence key is there (and in the email); the trial gets a key too, valid 14 days.
2. In the portal, download `ziptie_<version>.zip` (every release is listed: take the newest, unless your year of
   updates is over, §5). Unzip it and move the `ziptie` folder where it stays (for example `Documents`, not
   Downloads). The ZIP holds only what your pack includes.

**The ziptie folder** = the program, with ONE folder of yours inside:
```
ziptie/          the program (core.tox, the parts, defaults/, docs). An update replaces everything here but user/.
  user/          YOUR files (empty in the ZIP, never in any ZIP):
    shows/<project name>/   the show of each project: MIDI maps, layouts, cues, rig, looks, show saves
    default/                YOUR defaults: what a new project starts with (Setup › Defaults, below)
    library/                your fixture types + downloaded fixtures (every project)
    controllers/            the controllers you made, one .tox each (every project: MIDI › + Add)
    unsaved/                shows of projects not saved yet
```
Your .toe projects can be anywhere. Core › Setup has the folders (empty = the ones above): **Project folder** (the
program), **User folder**, **Library folder**: set one only to keep that data somewhere else (another disk, a cloud
folder).

**Defaults**: a new project starts with the defaults: the MIDI maps of the shipped controllers, the page layouts
(and with Lights, an empty rig). The program's `defaults/` holds ours (**Factory**: an update may improve them);
yours in `user/default/` win over them (**Yours**: an update never touches them). **Setup › Defaults** (its own tab,
apart from the show) lists them piece by piece: the screen layouts & pages and each controller's MIDI map. **Save** =
this project's becomes your default (every new project starts with it; your previous one goes to
`user/default/backup/`). **Load** = your default (else ours) replaces this project's (a MIDI map: Default becomes the
map in use, your maps keep their links; layouts: the old file goes to the show's `backup/`). **Load factory** = ours replaces this project's; yours
is KEPT (Load brings it back).

**A new project** (anywhere on the disk, nothing is copied into it):
1. Make a new TouchDesigner project and save it where you want it.
2. Drag **`ziptie/core/core.tox`** into `/project1`. Core finds the ziptie folder from where you dragged it. Only if
   it can't (Core loaded another way) does it ask with a folder dialog; the answer is saved in the project (Core par
   **Project folder**). Moved the folder later? Drag `core.tox` in again, or set Project folder.
3. Open the page: pulse the `core` par **Openui** (TouchDesigner window) or open http://localhost:9980 in a browser,
   and activate your key (below). **Core then adds the parts your licence includes** (AV, MIDI) by itself, in a
   second or two. Don't want one (e.g. MIDI)? Setup › Show › **Parts** › Remove (click twice); Add brings it back.
4. Save the project (Cmd+S / Ctrl+S). Its show is `user/shows/<project name>`; until the project is saved it sits in
   `user/unsaved/` and the page says so.

**Activate your key**: the page shows the licence screen until a key is active. Paste the key → **Activate** (needs
the internet once). One key covers 2 computers; every project on a computer uses it.
- **Trial key** (14 days): everything works, with a "ziptie · trial" watermark on the program, the program at most
  1280×720 and no show-file / snapshot saves (MIDI maps and layouts still save). When it ends, buy and activate the
  new key.
- **Checked only when the project starts**: nothing changes during a show. Offline is fine for 30 days after the
  last check; then connect once. A paid licence that cannot be checked runs like the trial until fixed: it never
  locks you out mid-gig.
- **New computer**: Setup › Show › License › **Deactivate this computer** on the old one first, or free it in the
  customer portal (https://polar.sh/mcode/portal, sign in with your purchase email).

**Fill the project**:
- **Demo**: Setup › Show › Parts › **Add demo content**: example scenes and effects go into your `scenes` and
  `effects` folders (names you already have are kept).
- **From another project of yours**: Setup › Show › **Import** › **Choose show…** → pick one of your shows (newest first; **Other
  folder…** for one elsewhere) → it lists what THAT show has, one row each: screen layouts & pages (its pages named),
  the MIDI map of each controller, the cue list, each show file (with LIGHTS: rig, light presets). Each row says
  *different* / *not in this show* / *same as this show*. Tick what to bring (same rows, and maps of a controller this
  project doesn't have, can't be ticked: your own controllers live in the project, add them first). What it replaces
  is kept in `backup/`.
- **Controllers**: plug in, switch them ON in the MIDI window, then map (§3).

**Updates**: download the new ZIP from the portal and unzip it. Move your `user/` folder from the old `ziptie/` into
the new one (replacing its empty `user/`), then put the new `ziptie/` where the old one was: same place, so your
projects keep finding it. (Installed with git? `git pull`: it never touches `user/`.) Every project gets the new code
the next time it opens. To go back, keep the old folder renamed (e.g. `ziptie-1.0.0`) until you trust the new one.
Check your show before a gig; never update right before one.

## 1. How it fits together
```
TouchDesigner project (any folder; the parts load their code from the ziptie folder)
 ├─ /project1/core      Core: the page, lock / panic, tempo (tap, Ableton Link), show folder, show files, recovery
 ├─ /project1/av        AV: scene and effect buses (preview / program), fades, master, freeze, user panels
 ├─ /project1/midi      MIDI: controllers → anything the parts publish, pickup (no jumps), LEDs
 ├─ /project1/scenes    your scenes: one COMP each, found by themselves
 ├─ /project1/effects   your effects: one COMP each
 └─ /project1/modules   extra panels: any COMP with an out1 + custom pars
```
- **Parts never talk to each other**: each one publishes *actions* (buttons: GO, CUT, blackout…) and *targets*
  (values: T-bars, master, every custom par of your scenes) to Core. A controller, the page and the search box all
  reach them the same way, through the same safety checks (lock, panic).
- **Show data lives in the show folder**, not in the product: `user/shows/<project name>/` in your ziptie folder
  (Core par `Showfolder`, relative to `user/`). Two projects with the same name share a show: rename one. It holds the MIDI maps (`midi/<controller>/`), screen layouts (`core/layouts.json`), show files
  (`*.json`) and `cache/` (recovery, thumbnails, logs; safe to delete when TD is closed).
  One project = one show folder, always automatic (Save As moves it along). To reuse another show's things: Import from….
- Ports used on this computer: 9980 (the page), 9985 (AV), 9981 (MIDI).

## 2. Playing a show
**The page** (TD window or http://localhost:9980). The top bar has the screens: **AV** (what you play;
**Perform** instead when LIGHTS is there too: AV and Lights side by side), **MIDI** (the mapping window) and **Setup** (tabs Visuals, Controllers, Outputs, Show). Right side: Blackout,
Panic, Lock and **More** (Search, Edit layout, Pages, Show files, Look, Fullscreen, Close window, Shortcuts).
**Pages** (More › Pages…): every page sits in the top bar or in Setup. Per page: rename (type), ↑ ↓ (order), **→ Setup**
/ **→ Top bar** (Show stays in Setup), **Delete** (your pages, click twice). **+ New page** makes an empty page of
yours in the top bar and opens Edit layout: add the panels you want. **Reset pages** = the built-in pages as shipped
(yours stay). Pages are saved with the show; Defaults › **Screen layouts & pages** makes them what new projects start with. **Close window**
(also the `core` par **Closeui**) closes TouchDesigner's ziptie window, even in fullscreen; **Openui** brings it back.
**One screen only** (a laptop): Fullscreen covers TouchDesigner's editor. To go back and forth, leave Fullscreen off
and make the ziptie window big (double-click its title bar). Then on macOS: **Cmd-`** switches between TouchDesigner's
windows, or give the ziptie window its own desktop (Mission Control: **+** for a new desktop, drag the window onto
it; three-finger swipe or Ctrl ← / → between them; in System Settings › Desktop & Dock turn off "When switching to
an application, switch to a Space with open windows" and "Automatically rearrange Spaces"). On Windows: Alt-Tab.

**Visuals**
- Click a scene tile = put it on **preview**; double-click = take it to program at once. **AUTO** fades
  preview to program in the fade time; the **T-bar** fades by hand; **CUT** switches at once. Effects work the same
  way on their own bus.
- **Add content by dropping a .tox** from the Finder on TouchDesigner's window: on the **Scenes** panel it goes into
  the scenes folder, on **Effects** into the effects folder, under the ones already there (a short hitch while it loads: not during a show).
- **Find**: press **/** to jump to the scene search, type, **Enter** cues the first match. **Auto / S / M / L** in a
  bank's header sets its tile size on that screen (AV and Setup › Visuals each keep their own; Setup starts on
  Auto, the tiles fill the panel). **MIDI page 1/2** next to the title = which tiles the controller's buttons reach now. Right-click a tile › **Colour tag** marks it with a colour.
- **Program**: **Guides** in its caption draws a safe area, thirds or a centre cross on the page (never in the output).
  The top bar's ON AIR shows the time since the last take. **Recent takes** (add it in Edit layout) lists the last 8
  scene + effect pairs: a click puts them back on preview.
- **Status bar**: right-click it (or Look › Customize…) to pick its entries, their order, its size and the graphs. It
  starts with what a show needs: Online, FPS, Load, Power (warns on battery) and MIDI (each controller + its page);
  CPU, GPU, RAM, Drops, VRAM and the version are there to switch on. **Reset** brings these defaults back.
- **Top bar**: right-click an empty spot of it (or Look › Top bar › Customize…) to switch entries on / off (tempo, Tap,
  Link, snapshots, ON AIR, clocks, Blackout, MIDI map). Panic, Lock and the screens always stay.
- **Arrange a bar**: while its popup is open, drag the pieces along the bar (top or status bar); an accent line shows
  where one lands (top bar: left, centre or right zone; Blackout / Panic / Lock move together). Nothing is clicked
  meanwhile; nothing moves while Locked. Reset puts every piece back.
- Keys: switch on the **Computer keyboard** controller (MIDI screen) and load its Default map: Space = AUTO,
  Enter = CUT, ← / → = previous / next scene, E = effect AUTO, B = fade to black, F = freeze (more below). Off = your
  keyboard does nothing to the show. While you type in a field, the keyboard is ignored.
- **Parameters**: the custom pars of the scene / effect you select. Sliders move only when you grab their knob (no
  jumps); click a number to type a value. Right-click a parameter › **Slider range…** sets its min / max (saved in
  the scene / effect itself). **Presets** (top of the panel): **Default** (always there: every parameter back to its
  default) and your own; click one to recall it (it stays highlighted). **Save** with a name = a new preset; Save with
  the name empty = into the highlighted one (Default: the current values become the defaults). Presets live in the
  scene / effect (its .tox carries them) and in show files.
- **Output**: level, fade to black, blackout, freeze.

**Safety**
- **Blackout**: every part goes dark (click toggles).
- **Panic**: hold 0.5 s. Every part goes to safe, the page and controllers can't trigger anything; hold again to release.
- **Lock**: click to lock the page (and paired devices); hold to unlock. MIDI and TouchDesigner stay live.

**Tempo**: one clock for everything. Top bar BPM (click, type, Enter), **Tap**, **Link** (Ableton Link). With Link on
and a peer, AV's AUTO waits for the next bar / beat (AV › Sync: quantise AUTO, fade unit seconds or beats); AUTO again =
now; CUT is never delayed. In your own networks (scenes, effects, modules): read the clock from Core's page
**Live** (`op.Core.par.Phase`, `Beats`, `Bar`, `Lfo1` …, read only) or wire Core's CHOP output **out_live** into
your network.

**Show output**: Core's first output, **out_program** (TOP), is the program: what goes to the projector / LED wall.
Wire it into your own Window COMP (or a Null / NDI / Syphon-Spout out, a mapping network) next to Core. Setup ›
Outputs lists the displays TouchDesigner sees. With LIGHTS: **DMX out** there switches Art-Net (your node's IP, or
empty = broadcast), sACN and an ENTTEC USB Pro (which universe it sends) on and off; all off until you turn one on,
and turning one on sends DMX to your fixtures. Below it, the DMX monitor shows every channel live.
Core's third TOP output, **out_ui**, is the whole ziptie window as a picture (no cursor, no window frame): wire it
into a Movie File Out TOP to record a tutorial or a demo of your set.

**Snapshots** (top bar, 8 slots): click an empty slot twice = capture every value now; click a slot = recall it
(morph seconds in the box next to the slots).

**Search** (top bar or Ctrl/Cmd+K): type part of a name ("blackout", "scene auto"). Enter runs the action, Shift+Enter
jumps to its control (it flashes). In TD's window click a panel first so the page has the keyboard.

**Set clock** (top bar, SET): ▶ starts / ❚❚ pauses a clock to follow your set; ↺ (click twice) puts it back to 0:00.
Mappable: Set clock start / pause, Set clock back to 0 (Clock group).

**Autosave** (Setup › Show, on by default): crash recovery. Its switch writes a crash-recovery file every 5 s when something changed;
after a crash the page offers Restore.

**Show files**: More › Show files › Save (every part's state under a name) / Load (click twice; refused while
locked). A show saved by an older ziptie opens (it is upgraded); one saved by a newer release is refused with a
message and nothing changes. The version you run: Setup › Show › Version (or switch **Version** on in the status bar).

**Crash recovery**: Core saves the state every 5 s. After TouchDesigner restarts, a banner offers **Restore** or
**Dismiss**; nothing is applied by itself.

**Layouts**: drag any seam between panels at any time (it snaps lightly to proportions and to other seams in line;
Alt = no snapping). More › Edit layout changes the panels of
the screen you are on (move, add, remove) and lists its **Layouts**: the built-in ones (AV: Pictures left, Mixer,
Big banks) and your own (name + Save; ✕ deletes), saved with the show. **Reset screen** goes back to the default. **Look** sets theme, two accents (12 colours or your own: **+**): **Accent 1** = the UI and PROGRAM (PGM), **Accent 2** = PREVIEW (PVW) and UI size
(Auto fits the window). **Cook times** puts each scene / effect's cost (ms per frame) on its tile on the playing
screens too (off: only when one gets heavy; always on Setup). Only program and preview cook: an idle tile shows its
last measured cost, dimmed. The number is the bigger of CPU and GPU time (they run in parallel); hover for both.

## 3. MIDI controllers
**Switch it on**: plug the controller in, open the **MIDI** screen and switch its chip **ON**. The computer keyboard
is on by default; hardware starts off. A new show starts with the default maps (§0 Defaults).

**The shipped map**: the **Pages** panel (MIDI screen) › **Maps** › **Default** = the controller's default map (yours
from `user/default` if you saved one, else ours; one page, Page 1). Default is read-only: change a link on it and a
map of yours, **Map 1**, is made with your change (Default stays as it is):
- **Launch Control XL MK2**: knob rows free (Learn them to your scenes' parameters), sliders = scene T-bar, effect
  T-bar, master; track focus buttons = cue scenes 1-8, track control buttons = AUTO, CUT, effect AUTO / CUT, freeze, FTB,
  blackout; ◀ ▶ / ▲ ▼ = scene / effect pages.
- **APC Mini MK1**: grid rows 1-2 = scenes 1-16 (Shift = take), rows 3-4 = effects 1-16; bottom row = AUTO, CUT,
  effect AUTO / CUT, freeze, tap, FTB, blackout; row 5 = scene / effect presets; faders 1-2 = T-bars, 3-8 free,
  Master = master.
- **Computer keyboard**: 1-4 cue scenes 1-4, 5-8 cue effects 1-4, R = next page; Space AUTO, Enter CUT,
  ← / → previous / next scene, E effect AUTO, B fade to black, F freeze. Works while TouchDesigner has the keyboard; remap any key like a MIDI control.
- **Panic** from a controller: hold the learn button (LCXL Record Arm, APC Track 8) for 2 s.

**Map your own** (three ways)
- **MIDI map mode** (top bar **MIDI map**): every mappable control shows a chip; click one, move a knob: mapped. The
  strip at the bottom shows the last knob moved, where the next learn lands (which controller page), Undo / Redo,
  and the selected control's range (Min / Max, curve, invert). **Chain** learns several controls in a row. Esc ends.
  The move that links a control already drives it: the value follows the way you move, scaled so knob and value meet
  at the latest at the end you are turning toward (no jump, no dead zone); from there it follows 1:1.
- **From TouchDesigner**: **From TD** in the MIDI links panel (AV) (or the MIDI screen's **Learn from TD**), then change
  a custom par in TouchDesigner's own parameter window (select its COMP first), then move a knob: mapped.
- **MIDI screen**: **Browse** lists what can be linked (scenes, effects, Core…); click one and **To link** shows its
  actions and parameters, each with **Learn** (then move a control on any controller: linked on that controller's
  current page) and a chip per link it already has (click it to open that link in MIDI links). With a control picked
  on the drawing, **Link <control>** links it in one click. **⚠ Conflicts** shows in Browse only when there are some.
- **The drawing** shows each control's LED colour on the control itself (knob arc, fader bar, button face), in the
  colour the controller really shows: flat green / red / yellow / amber, the same on every theme (never the accents).
  An APC track button (red LED) is always drawn red, a scene button (green LED) green. Blinking = colour ↔ off.
- **Every controller's links at once**: MIDI links has one section per controller (its dot: connected / on / off /
  unplugged). Each link is one line: control · page (lit when the controller is on that page) · what it drives · live
  value (while a knob picks up, a tick shows where the knob is) · ×. Click a line to open its settings: Min / Max,
  ABS / REL, curve, steps, rise / fall / filter, or a button's envelope (delay, attack, peak, decay, sustain, release).
- **Find what a control drives**: click a mapped control (the drawing or a MIDI links row): its parameter flashes in the
  Parameters panel, which switches to that scene / effect if it is on program or preview; otherwise MIDI says where it is.
- A mapped knob **picks up**: it does nothing until it reaches the current value, then follows (no jumps). Its LED
  says where it stands: green = following, red blinking = the value is elsewhere on air, red dim = not moved yet.

**Pages**: a controller can have up to 8 pages, each with its own links, and you name them (a new map has one,
**Page 1**). The **Pages** panel (MIDI screen) shows every controller with its page buttons; pick a controller, then
a page tab: rename, move (◀ ▶), delete or **+ Page**; below, its **Maps** (Default, your maps, **+ New**). On the controller, a button mapped to **page**
goes to the next page (APC Device, LCXL Mute, keyboard R; pages where nothing works are skipped), `page.prev` to the
one before (e.g. Shift + the page button), `page.1`… to a given page. Shift + a control uses its Shift link on every
page (e.g. pad = take the effect, Shift + pad = cue it), on any controller with a Shift button set.
**Maps**: one map per controller is always highlighted: the one in use (every page). **Default** is read-only (a
change makes **Map N**). **Your maps** keep every change at once: click another map to switch, nothing is lost, no
question. **+ New** = an empty map; double-click a map to rename it; ✕ twice deletes it (kept in the show's
`backup/`). Undo brings back the links and the map that was in use. Your default for new projects: Setup ›
**Defaults** › Save (from the map in use). Renamed a
scene or a par? **Check** (MIDI screen) lists the rows that point nowhere and offers the likely new name in one click.

**Your own controller** (Setup › Controllers). The LCXL MK2, APC Mini MK1, LPD8 MK2 and the computer keyboard come
ready; 27 more models import from the controller library (**From the library…**). Anything else:
The tab has four panels: the **Controllers** list, the **Drawing** (the capture row on top, the page tabs, the drawing
or the **List** view, the LED strip under it), **Controller** (what the controller is: name, learn / shift buttons,
layout, LED setup, default map) and **Control** (what you selected).
1. **New**: type a name, **+ New**. An empty controller shows three steps right in the drawing.
2. **Port + Record**: pick its MIDI port in the capture row (**port ▾**; green dot = plugged in), press **● Record** and
   move every knob, fader and button once. A knob and a fader send the same kind of message, so switch **as** to
   **faders** before moving the sliders (buttons are found by themselves).
3. **Templates / pages**: the tabs under the capture row. A controller with templates on another channel (the LCXL's
   User / Factory): switch template and move a control; the tabs ask **"Channel 9 sends the same controls · New
   page"**. Click the open tab to rename it, change its channel or remove it; **+ Page** adds one by channel.
4. **Arrange and name**: drag controls on the drawing (Shift / Cmd-click or a box for several, drop one on another to
   swap, arrow keys nudge). Several selected: **Name all** (`Send#` = Send1, Send2… top row first, left to right),
   **Kind all**, **Group all**. **Delete** removes the selection; **Undo** (Cmd / Ctrl+Z) steps back. **List** (top of
   the Drawing panel) shows every control as a row: name, kind, message, channel, LED, group.
5. **LEDs**: an **LED** is the light inside a control; its number is the note / CC ziptie sends to light it. A control
   with an LED has its pad / knob cap / fader track tinted in the colour that LED can show (red only, green only;
   several colours = grey, swatch = the colours side by side); no tint = no LED. An LED **type** is a name for one
   set of colours (APC: `grid` = the 8×8 pads, red · green · yellow). The strip **LED colours** under the drawing counts each type; click one to select those controls (the List view shows each
   LED number, yellow = not the control's own number).
   **Copy LEDs from …** (Controller › LEDs) when ziptie knows a similar controller. Otherwise select controls
   and use the **LED** box (Control panel): **No LED**, **Own number** (+ an offset) or **Number**, then their **Type**;
   **Test** lights them. Not sure how a control's LED is lit? Select it, **Find…**, **Next ▸** until it lights,
   **It lit!** Set the off / on values of a type with the colour slider (Controller › LEDs › Try on).
6. **Save**, then **Add to this project**, and map it like any other controller.
**Save** puts the controller in your project: a COMP **`controllers/<name>`** next to `midi` (tagged **yours** in the
list). Inside: **`controls`** (one row per control: kind knob / fader / button / pad / key, channel, message, number,
LED), its MIDI In with every control named on **`out1`** for your own networks, its **`midiout`** (the LEDs go out
there) with **`led_state`** (what each LED shows), and the description MIDI reads: `profile` (the full description),
`names`, `palette`. It is saved with your .toe, and Save also puts a copy in `user/controllers/<name>.tox`: in any other project it is in
MIDI's **+ Add** menu as *<name> (yours)*. The controller is only the hardware (controls, LEDs, colours); what each
control does is the map (your Default map, or this project's), kept apart. To drop it from that list, delete the .tox.
Its Default map is `user/default/midi/<name>/map.tsv` (Setup › Controllers › Default map › **Use this project's map as the default**). Edit it in
Setup › Controllers; `names` / `palette` can be edited in TouchDesigner too (MIDI follows). The LEDs light once they are set up (Setup › Controllers › LEDs). A controller from the library becomes one of these when you save it.
While you record, a controller of the show on the same port goes quiet, so nothing on air moves. A controller you made
can be deleted (**✕**, then **Delete?**); a copy is kept as a .tox in the show folder's `backup/controllers/` (drag it
back into `controllers` to restore it).

**Your controller as a COMP** (anything TouchDesigner reads: MIDI, OSC, a panel, a sensor):
1. Drag `templates/controller.tox` into the **`controllers`** folder next to `midi` (made for you; MIDI's par
   *Controllers folder* names it) and rename it: the controller is called after the COMP.
2. Its **`out1`** CHOP is all MIDI reads: **one channel per control, values 0..1**, channel name = control name
   (`b1`, `pad3` … = buttons, `f1`, `fader2` … = faders, the rest knobs). Inside, feed it from anything: the template
   has a hand-moved `stand_in` and a `midi_in` (pick its Device ID, turn Active on, name the channels in `rename`, set
   `source` to 1).
3. It shows in Setup › Controllers tagged **your COMP**: open it to set names, kinds, the drawing and which controls
   have an LED, then **Save** (the profile goes into the COMP, a text DAT `profile`, so it travels with it). **Add to
   this project**, switch it **ON** on the MIDI screen and map it like any controller.
4. **LEDs**: MIDI writes the table **`leds`** inside it (`control red green value`, red / green 0-3, blinking done;
   value 0..1); `leds_chop` turns it into channels for a MIDI Out, DMX … No `leds` table = no LEDs.
Renaming the COMP makes a new controller (the old maps stay in the show folder).

## 4. Adding your own things
ziptie's own parts (`core`, `av`, `midi`, `lights`) are locked: you can't open them. Everything you make lives NEXT to
them, in the folders they create (`scenes`, `effects`, `modules`, `looks`, `lightfx`, `controllers`) and in your show
folder; the parts read it from there. Tempo in your networks: Core's page **Live** (read only) or its CHOP output
**out_live**.
- **A scene or an effect**: a COMP in `/project1/scenes` (or `/project1/effects`) with an `out1` TOP. Give it a custom
  page with the pars you want to play and set each par's slider range (normMin / normMax): that is the knob's range.
  Read them inside with `parent().par.Name`. It shows up as a tile, its pars in Parameters and as MIDI targets
  (`av.par.scene.<name>.<Par>`). Only the scenes on the two buses cook, so a big library costs nothing.
- **A panel**: a COMP in `/project1/modules` (or tagged `avmodule`): `out1` = its preview, custom pars = its
  controls; pars named Azimuth / Elevation / Distance orbit with the mouse in the preview.
- **Any network of yours, controllable** (no code):
  1. Drag `templates/corepars_template.tox` into your project (next to `core`, or up to 3 levels below) and rename
     it, e.g. `my_look`.
  2. Its custom page **Controls** = what you play. Add pars there: Float / Int (with a sensible slider range), Toggle,
     Menu, colour, **Pulse** (a one-shot button) or **Momentary** (a button you hold).
  3. Use them inside with expressions like `parent().par.Speed`. Keep the pars themselves plain values: a par with an
     expression on it cannot be played.
  4. Pars on a page named **Setup** stay private.
  5. They appear as `user.my_look.Speed` …: MIDI learn, search, snapshots. Two COMPs with the same name: only the
     first works; rename the other. Renaming later means re-learning its MIDI links.

## 5. When something goes wrong
**Licence messages** (Setup › Show › License):
- *every computer of this licence is in use*: Deactivate on the old computer, or free it in the customer portal.
- *licence key not found, revoked…*: copy the key again from the order email; a refunded key stops working.
- *not checked online for N days*: connect to the internet, then **Check now** (or reopen the project).
- *clock set back*: set the computer's date right, then Check now.
- *updates ended on …*: your year of updates is over; releases from before that date keep working: download one of
  them from the portal (each ZIP name carries its version; the CHANGELOG has the dates).
- *licence expired on …*: the trial key ended: buy, then Activate the new key.

**Report a problem** (More › Report a problem…): write what happened and what you did just before, click **Make
report**. It saves one zip in the show folder's `cache/reports/` (**Show in folder** opens it): the logs of the last
sessions, the project's errors, versions and this computer's setup, plus (if you tick it) the show's text files.
Nothing is sent anywhere: email the zip to ma.codeeee@gmail.com. Make it soon after the problem: the last 10 sessions
are kept.

**Common things**
- *The page in TD's window is black except the live pictures*: the Web Render TOP in `core/ui` is bypassed: select it
  and press Cmd/Ctrl+B again.
- *A controller does nothing*: is its chip ON in the MIDI screen? Is the control mapped on the page the controller is
  on? MIDI screen › **Check** lists what is wrong.
- *A knob moves nothing*: it waits for pickup: turn it through the current value (only right after a learn does it
  move at once, see MIDI map).
- *A par of my scene does not show up*: it needs a custom page that is not called `Setup…`, and a plain value (no
  expression).
- *Frame drops*: the status bar shows fps and drops; a scene's cook time shows on its tile. Measure without other
  heavy apps or agent tools connected to TD.
