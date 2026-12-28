# xLODGen without clicking (2026-12-08)

Small helpers that fill in and run xLODGen's "LODGen Options" box by Windows messages: no mouse, no focus taken.
Written for xLODGen 132 in FNV mode at any screen scale (positions are stored at 100% and scaled). Start xLODGen from
Mod Organizer first (`ModOrganizer.exe "moshortcut://:xLODGen"`), wait for the options box, then:

| Step | Command |
| --- | --- |
| Terrain settings, all four levels, read back | `python xl_set.py terrain` |
| Objects + trees settings, read back | `python xl_set.py objects` |
| Just read what is set | `python xl_set.py read` |
| Count / tick map areas (Space toggles; item 0 starts ticked) | `python xl_ws.py count`, `python xl_ws.py toggle 1 54` |
| Picture of the box (for checking) | `python xl_shot.py out.png` |
| Press Generate / Cancel, list controls | `python xl_win.py click "Generate"`, `python xl_win.py list` |
| Wait until the run is done; save the log | `python xl_wait.py`, `python xl_log.py run.log 30` |

One world only: item 0 is `WastelandNV` and starts ticked, `python xl_names.py` lists all 55 by number; the Mojave's objects run takes one minute (2026-12-28).
Beside another window's work: set `xLODGenx64` to BelowNormal before Generate, its helpers take that over.

Facts learned: "Protect Borders" and "Hide Quads" exist only on LOD4; "Bake specular" needs "Bake normal-maps" first;
"Occlusion" is greyed out in FNV mode; the per-level values are kept when "Settings for" is switched by message.
Values come from `docs/ttw-vr-mod-trail.md` section 6b.
