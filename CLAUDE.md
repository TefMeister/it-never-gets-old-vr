# Fallout: TTW VR (this folder)

The "Fallout VR - Lanes" desktop shortcut opens Claude here, usually while Tefa is in the headset looking at this
window through Virtual Desktop's window view. Answers there: short, plain, a few lines, no tables wider than the window.

- **Controls questions:** answer from `docs/ttwvr-controls.md` first. If it is not there, say so plainly and offer to
  look in KUPOkinz's guide (`D:\TTW VR install kit\stepbystepTTRinstallguide.txt`) or the TTWVR settings file.
- **First thing in every session here:** `python tools/new_versions.py` (NV Combat, NV Workshop, NV Destruction). Something newer: tell Tefa in the
  first reply, in plain words (2027-01-02: *"please do let me know when a newer version is out"*).
- **Install / reinstall:** `INSTALL.md` (the step-by-step guide for anyone, non-technical). `docs/ttw-vr-plain-install.md` is the older story.
- **⚠️ AFTER EVERY CHANGE TO THE LIST, GO OVER `INSTALL.md` AGAIN, EVEN WHEN NOTHING CHANGES (Tefa 2026-12-08):** run `python tools/install_guide_check.py` (it lists what changed since the last check), read the guide through and fix it in plain words, then `--stamp`. It must stay something Tefa can follow alone, without any AI help.
- **What is installed, versions, links, how our own mods are built:** `docs/ttw-vr-mod-trail.md`. Every mod added,
  removed, updated or rebuilt, and every setting changed, goes into it (tables + change log) the same session.
- The VR mod itself is KUPOkinz's TTWVR (Tale of Two Realities); our own modlist is being built (back in work 2026-12-08; see
  `claude-memory/next/it-never-gets-old-vr.md`). Wabbajack plan: `docs/wabbajack-packing.md`.
- **Live connector:** MCP server `fnv` (HUNK2's fnv-mcp), profile `TTW VR - MCP` in Mod Organizer; see the trail, section 1b.
  It sees all of TTW (Capital Wasteland too). Full control since 2026-12-08 (Tefa: "you can make changes!"), in profile `TTW VR - MCP` only.
