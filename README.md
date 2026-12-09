# ziptie 1.0.0

Live visuals for **TouchDesigner 2025** (macOS or Windows), played from one controller. By mcode visuals.
Site, guide and changelog: https://ziptie-live.github.io

- **Scenes and effects** you build in TouchDesigner, on program / preview: cue, CUT, AUTO, T-bar; effects on their own
  A/B bus; fade to black, blackout, freeze, master.
- **MIDI**: Launch Control XL MK2, APC Mini MK1 or your own controller, every control mappable by Learn, pickup (no
  value jumps).
- **One control page** in a TouchDesigner window or a browser; lock, panic, crash recovery, tap / Ableton Link.

**Install** (step by step: [docs/GUIDE.md](docs/GUIDE.md) §0): move this `ziptie` folder where it stays (for example
Documents, not Downloads), then drag `core/core.tox` from it into any TouchDesigner project. Core adds the parts your
licence includes. Examples: Setup › Show › Parts › **Add demo content**. **Your files** live in `user/` inside this
folder: shows (each project's MIDI maps, layouts, cues, rig), `default/` (what new projects start with: Setup › Show ›
**Save as default…**) and the fixture library. **Updates** (never right before a gig): unzip the new version, move
your `user/` folder into the new `ziptie` folder (replacing its empty one), then delete the old folder. With git:
`git pull` (your `user/` is never touched).

**Licence**: the AV pack (Core + AV + MIDI) or a free 14-day trial key (watermark and limits). Activate in Setup ›
Show › License. Your keys: https://polar.sh/mcode/portal . Terms: [LICENSE](LICENSE). Credits and trademarks:
[CREDITS.md](CREDITS.md). Support: ma.codeeee@gmail.com, or More › Report a problem. (c) 2026 mcode visuals.

Manual: [the guide](docs/GUIDE.md) (also on https://ziptie-live.github.io/guide/) · changes: [CHANGELOG.md](CHANGELOG.md).
