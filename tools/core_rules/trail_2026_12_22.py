# One-off, 2026-12-22: write the four new mods into the mod trail and fix one sentence of core-rules.md.
import io, re
p = 'docs/ttw-vr-mod-trail.md'
s = io.open(p, encoding='utf-8').read()
rows = [
 "| 5a | Bridge - Titans settings for VR | **OURS.** Titans' settings with the screen effects off for VR: no blood on the screen, no explosion shake, no footstep or landing camera shake | 2026-12-22 | `tools/core_rules/add_mods_2026_12_22.py` | built | One file, `config\\TNW_Titans.ini`, a copy of the INI download with `iBloodSplatters = 2`, `iExplosionShake = 2`, `iFootstepCameraShake = 0`, `iLandingCameraShake = 0`. Must sit above the INI download. |",
 "| 5b | Titans of The New West INI | The settings file of Titans of The New West | 2.1.50 | nexusmods.com/newvegas/mods/78688 | `2026-12-22\\Titans of The New West INI-78688-2-1-50-1767521419.7z` (7294eb512661e8cc) | As is: `config\\TNW_Titans.ini`. |",
 "| 5c | Titans of The New West | Power armor made big and heavy: new models, animations, footsteps, stats (Tefa 2026-12-22: one of the mods \"we definitely need\") | 2.1.51d | nexusmods.com/newvegas/mods/78688 | `2026-12-22\\Titans of The New West-78688-2-1-51d-1771136133.7z` (d546a14ecbb9034d) | As is. Plugin `Titans of The New West.esp` (last in the load order). Its scripts ask for JIP LN, JohnnyGuitar, ShowOff and kNVSE: all in the list. NOT STARTED YET with TTWVR: how its third-person armor and animations sit with the VR body is to be seen. |",
 "| 5d | Bridge - NV Destruction settings | **OURS.** NV Destruction's settings with its view shake off for VR | 2026-12-22 | `tools/core_rules/add_mods_2026_12_22.py` | built | One file, `NVSE\\Plugins\\NVDestruction.ini`, a copy with `bCollapseShake=0`. Must sit above NV Destruction. |",
 "| 5e | NV Destruction | Breakable cover: rounds cut holes in fences, barricades, crates, vehicles; walls give way (momusdigital; one xNVSE plugin, no .esp) | 1.0.0 | nexusmods.com/newvegas/mods/101160 | `2026-12-22\\NV Destruction 1.0.0 101160 1.0.0 2026-12-20T00-59Z ijCUEU3J.zip` (b10e43119dbcf8a3) | As is: `NVSE\\Plugins\\NVDestruction.dll`, `.ini`, three `.tsv`. Its readme: Tale of Two Wastelands \"not tested\". NOT STARTED YET here. Proof it runs: `NVDestruction.log` beside the DLL says `NV Destruction 1.0.0`. |",
]
m = re.search(r'^\| 6 \| TTWVR \|.*$', s, re.M)
assert m
old6 = m.group(0)
new6 = ("| 6 | TTWVR 2026-12-21 | **KUPOkinz's VR mod** (Tale of Two Realities), the newest version Tefa downloaded 2026-12-22 | 1.3h4 (its own meta.ini; files to 2026-12-21) | TTWVR Discord (KUPOkinz) | `2026-12-22\\TTWVR (1).zip` (6fe0011c396cf013) | Unpacked exactly as downloaded into its own mod folder. Against the December release 5 of 802 files differ: `TTWVR.dll`, `TTWVR.ini` (his defaults now Sharpness 75 %, Fov Render 75 %; ours in `Bridge - TTWVR settings` still win), `ttwvr_dlss_host.exe`, `ttwvr_rt_host.exe`, `ttwvr_voice_host.exe`; the data pack `TTWVR.dat` is the same. The December release stays in the list as mod `TTWVR`, unticked, to go back to. NOT STARTED YET. |")
s = s.replace(old6, '\n'.join(rows) + '\n' + new6)
s = s.replace("Vurt's WFO.esm, Flora Overhaul.esp\n```", "Vurt's WFO.esm, Flora Overhaul.esp, (the LOD plugins), Titans of The New West.esp\n```", 1)
log = ("- 2026-12-22: Tefa's four downloads in, both profiles (`TTW VR`, `TTW VR - MCP`), nothing started yet: TTWVR 1.3h4 as "
       "mod `TTWVR 2026-12-21` (the December one unticked), NV Destruction 1.0.0, Titans of The New West 2.1.51d + its INI, "
       "and two settings mods of ours that switch their screen shakes and screen blood off for VR (rows 5a to 6). Profile "
       "files backed up beside themselves as `.bak-2026-12-22`. Install guide gone over: Wabbajack fetches the two Nexus "
       "mods by itself; nothing new for a person to do by hand. Also started: the core rules (`docs/core-rules.md`).\n\n")
k = s.index('## 7. Change log')
k = s.index('\n\n', k) + 2
s = s[:k] + log + s[k:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)

p = 'docs/core-rules.md'
s = io.open(p, encoding='utf-8').read()
a = s.index('Plus **4 Honest Hearts workbench crates**')
b = s.index('So about **440 books**.')
s = s[:a] + ("Plus **4 Honest Hearts workbench crates** (three survivalist caves and one more), whose loot list can hand out a\n"
             "book picked at random from seven skills (Barter, Lockpick, Medicine, Repair, Science, Sneak, Speech) and names\n"
             "Science once more directly; how many books a crate really gives is ❓ to read in the game. For \"not a point more\n"
             "or less\" the random pick has to become fixed books. ") + s[b:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
