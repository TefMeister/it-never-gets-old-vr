# Mountains on the Mojave horizon (FO-116), 2026-12-28

Tefa, after our far view and SpringHeelJon's were compared: *"ok awesome please add his"*. We took the mods his list uses for it, not his files.
Installed in both profiles, **never started in the game**. Everything needed to do it again: `docs/ttw-vr-mod-trail.md` section 6b.

**What was found**
- Two kinds of far mountains. Mojave Mountain Ranges' "LOD Files" are ordinary far things: xLODGen bakes them. Mojave Mountains are "imposters": things a map region shows from anywhere, so
  the region must be in every cell, and the last plugin that writes a cell decides `[measured]`.
- Mojave Mountains loaded last undoes 12 cells of other mods and nothing else that matters `[measured]`; our plugin puts those back.
- Mountain Ranges' two plugins place the same 73 things. SpringHeelJon's list has both on; one is enough `[measured]`.
- The three mods are not the main reason his Mojave looks fuller: 1,296 of his 9,404 extra spots. The source of the other 8,108 was not looked for.
- The game's order of plugins comes from their file dates, shared by all profiles (trail, section 5) `[measured]`. It nearly put Core Rules into the middle of the test profile.

**What did not work, so nobody tries again**
- `os.path.getmtime` / `exists` of Python 3.12 inside Mod Organizer's virtual folder says "not found" for files that are there; open the file and use `os.fstat`.

**Not known yet:** whether KUPOkinz's mod draws imposters in the headset; the cost (+2.5 % points for the whole Mojave far view, the imposters come on top: 63 things, about 295,000 points
if all are in view) `[hypothesis]` that it is small.
