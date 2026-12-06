# Mod catalog

Makes `docs/what-every-mod-does.md`: one plain line per mod in the list.

1. `python modscan.py 260 mods.json` reads the list's main profile, the rung profiles and each mod's `meta.ini`
   (section, first rung, Nexus id, the start of its Nexus description).
2. `descriptions.tsv` holds the hand-written one-liners, keyed by the mod's number in `mods.json` (2026-12-06).
   When the list changes, re-run step 1 and write lines for the new numbers.
3. `python build_doc.py <folder with mods.json and desc*.tsv> ../../docs/what-every-mod-does.md`.
