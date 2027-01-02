# TTW VR: the full trail of what we use and what we changed

Started 2026-12-07 (Tefa: *"please leave a very detailed trail of what we mod and what mods we use - links to nexus or
wherever else we get them from and detailed install instructions, versions of the mod, super detailed"*).

**The guide for anyone installing is `INSTALL.md`** (go over it after every change: `tools/install_guide_check.py`).
**This file is the record.** Every mod added, removed, updated or rebuilt, and every setting changed, gets a line here
in the same session (the change log at the bottom, and the tables kept current). `docs/ttw-vr-plain-install.md` keeps
the story of how the setup came about; this file is what is in it now and how to make it again.

- **Mod Organizer folder:** `C:\Modlists\TTW VR` (portable Mod Organizer 2.5.2), profile **`TTW VR`**.
- **Game folder:** `C:\Steam\steamapps\common\Fallout New Vegas` (Steam).
- **Install kit (every download kept, so nothing has to be found again):** `D:\TTW VR install kit\` and its subfolder
  `2026-12-07 evening (Best of Times + TTWVR Dec)\`; our own built mods in that subfolder's `our built mods\`.
- **Guides followed:** Best of Times (thebestoftimes.moddinglinked.com), up to its Performance Guide link, then
  KUPOkinz's TTWVR guide (TTWVR Discord; a copy is in the kit as `stepbystepTTRinstallguide.txt`).
- **Fingerprint** = the first 16 characters of the archive's SHA-256, so a fresh download can be checked against ours
  (`sha256sum <file>` in Git Bash, or `Get-FileHash` in PowerShell).

## 1. Underneath Mod Organizer: the games and the tools

| Piece | Version | Where from | Kit file (fingerprint) | How it goes in |
| --- | --- | --- | --- | --- |
| Fallout 3 GOTY | Steam, current | Steam | (Steam) | Install, start once to the main menu, quit. Needed only as TTW's source. |
| Fallout: New Vegas | Steam, current | Steam | (Steam) | Install, start once to the main menu, quit (writes the My Games INIs). |
| Tale of Two Wastelands | 3.4 (installer 3.4.0, 2026-06-11) | ttw.gg (links to mod.pub) | `Tale of Two Wastelands 3.4-133-3.4.0-2026.06.11-[mod.pub].7z` (86c540987beb1175) | Unpacked to `C:\TTW install`, run, output (about 18 GB) straight into the Mod Organizer mod folder `Tale of Two Wastelands`. Needs both games installed and started once. |
| Mod Organizer 2 | 2.5.2 | github.com/ModOrganizer2/modorganizer/releases | `Mod.Organizer-2.5.2.7z` (e6376efd87fd5ddd) | Unpacked to `C:\Modlists\TTW VR`, portable instance, game = TTW, game path = the New Vegas folder. |
| xNVSE (script extender) | 6.4.9 | github.com/xNVSE/NVSE/releases | `nvse_6_4_9.7z` (81fb0638f87b2c82) | Copied STRAIGHT INTO THE GAME FOLDER (Best of Times' way): `nvse_1_4.dll`, `nvse_editor_1_4.dll`, `nvse_loader.exe`, `nvse_steam_loader.dll` (+ their `.pdb`). Not a Mod Organizer mod. |
| FNV 4GB Patcher | 1.5 | nexusmods.com/newvegas/mods/62552 | `4GB Patcher-62552-1-5-1618787921.7z` (51655788e8454cb8) | `FNVpatch.exe` copied into the game folder and run once there. It patches `FalloutNV.exe` (lets the game use more than 2 GB) and keeps the original as `FalloutNV_backup.exe`. With it, xNVSE loads by itself when the game starts. |
| Root Builder (Mod Organizer plugin) | 5.1.1 | Nexus, Kezyma's Root Builder | `rootbuilder.5.1.1.zip` (902f1edf7ccae8fa) | In Mod Organizer's `plugins` folder but **not used** (xNVSE went into the game folder instead). |

Also in the game folder, origin not written down at the time: `atimgpud.dll`, `steam_api.dll` (dated 20:45 that
evening) and `libvorbis.dll`, `libvorbisfile.dll` (20:53). Steam's own files are dated 20:42. `[inferred-static]`:
they arrived during the evening's install; which step put them there is not recorded.

### 1b. The live connector: fnv-mcp (for us only, NOT part of the list)

HUNK2's fnv-mcp (github.com/HUNK2/fnv-mcp, MIT, beta 0.5.2b, commit 2941f46 of 2026-11-30; built on 2Shay's
geck-mcp-nv): 139 `fnv_*` tools that read (and, when allowed, change) the running FalloutNV.exe through a small xNVSE
plugin, the "engine companion", over a local named pipe (remote clients refused; no network code, read 2026-12-08).
**TTW is all inside FalloutNV.exe, so it sees the Capital Wasteland as well as the Mojave**; Fallout 3's own exe is
never used. Set up 2026-12-08:
- Clone `~/github-backups/_outside/fnv-mcp`; its Python in `bridge\.venv` (pinned packages + capstone 5.0.7).
- Zig 0.14.1 from the winget catalogue (`zig.zig`, quiet installer). Engine map from our fnv_decomp checkout on D:
  (68,657 functions, 2,602 classes) in `bridge\state\engine_map.json`.
- Project file `bridge\projects\ttw-vr.json`: our Mod Organizer, **its own profile `TTW VR - MCP`** (a copy of `TTW VR`
  with its own saves `Saves\TTW VR MCP\`, seeded with Save 6 Megaton, and `bAlwaysActive=1`), run button "Tale of
  Two Wastelands", `engine_control = "full"` since 2026-12-08 (Tefa: *"you can make changes!"*; it may write memory,
  call engine functions, run console lines and load code into the game; changes to the running game are journaled and
  `fnv_undo` reverses them).
- The companion (`fnvmcp_engine.dll`, build 74374f03f097ef5c) is the mod `fnvmcp engine companion`, ON only in
  `TTW VR - MCP`. The play profile `TTW VR` and the list are unchanged (`tools/install_guide_check.py` counts only the
  mods on in `TTW VR`).
- Registered for every Claude Code session as MCP server `fnv` (user scope); its tools appear after a restart.
- Not tried live yet: the first start of `TTW VR - MCP` in the headset, then `fnv_status`.

## 2. The mods, in Mod Organizer's order (top wins any file clash)

`modlist.txt` lists them the same way (first line = top = wins). "Plugin" = the file that goes in the load order.

| # | Mod Organizer name | What it does | Version | Where from | Kit file (fingerprint) | Install notes |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | TTW VR main menu picture | **OURS.** Tefa's poster as the main menu background | 2026-12-07 | built, section 3 | `our built mods\` | Must sit above TTW (wins over the picture in `TaleOfTwoWastelands - Textures.bsa`). |
| 2 | Bridge - smooth sky | **OURS.** Fine grain in the tonemapper so the sky has no rings at dawn and dusk (FO-012) | 2026-12-07 | built, section 3 | `our built mods\` | Must win over Vanilla Plus Tonemapper (same three file names). |
| 3 | Bridge - water fades into the far look | **OURS.** Near water fades into the far water's look; the crack between them closed (FO-002) | 2026-12-07 | built, section 3 | `our built mods\` | Needs Shader Loader and `bAllow30Shaders=1` (section 4). |
| 4 | Vanilla Plus Tonemapper | Replaces the game's brightness/colour step (the base our smooth sky is built on) | 1.1.2 | nexusmods.com/newvegas/mods/91500 | `Vanilla Plus Tonemapper-91500-1-1-2-1742872805.7z` (2afb804fad68135f) | Unpack as is: `Shaders\Loose\ISHDRBLENDINSHADER*.pso/.vso` (6 files). Needs Shader Loader. |
| 5 | Shader Loader - NVSE | Lets the game load loose shader files (`Shaders\Loose`) | 1.4 | nexusmods.com/newvegas/mods/87814 | `Shader Loader - NVSE-87814-1-4-1771548403.7z` (187fa69b67ba7c50) | Unpack as is: `nvse\plugins\Fallout Shader Loader.dll` (+ `.pdb`). |
| 5a | Bridge - Titans settings for VR | **OURS.** Titans' settings with the screen effects off for VR: no blood on the screen, no explosion shake, no footstep or landing camera shake | 2026-12-22 | `tools/core_rules/add_mods_2026_12_22.py` | built | One file, `config\TNW_Titans.ini`, a copy of the INI download with `iBloodSplatters = 2`, `iExplosionShake = 2`, `iFootstepCameraShake = 0`, `iLandingCameraShake = 0`. Must sit above the INI download. |
| 5b | Titans of The New West INI | The settings file of Titans of The New West | 2.1.50 | nexusmods.com/newvegas/mods/78688 | `2026-12-22\Titans of The New West INI-78688-2-1-50-1767521419.7z` (7294eb512661e8cc) | As is: `config\TNW_Titans.ini`. |
| 5c | Titans of The New West | Power armor made big and heavy: new models, animations, footsteps, stats (Tefa 2026-12-22: one of the mods "we definitely need") | 2.1.51d | nexusmods.com/newvegas/mods/78688 | `2026-12-22\Titans of The New West-78688-2-1-51d-1771136133.7z` (d546a14ecbb9034d) | As is. Plugin `Titans of The New West.esp` (last in the load order). Its scripts ask for JIP LN, JohnnyGuitar, ShowOff and kNVSE: all in the list. NOT STARTED YET with TTWVR: how its third-person armor and animations sit with the VR body is to be seen. |
| 5c-1 | Bridge - NV Combat settings for VR | **OURS.** NV Combat's settings with every part that moves the player's view, aim, gun or body off (50 switches), the headset does those (FO-118) | 2026-12-29 | `tools/fo4_mods/install.py` | built | One file, `NVSE\Plugins\NVCombat.ini`. Must sit above NV Combat. **SWITCHED OFF, never started.** |
| 5c-2 | NV Combat Animations | Fallout 4's animations for people, deathclaws and the player, made on this PC from the person's own Fallout 4 | 0.1.0 | built by NV Combat's Animation Builder | `2026-12-29\NV.Combat.Animation.Builder.0.1.0.zip` (be140618a2eea218) | Section 6c. ⚠️ Made of Fallout 4's files: never uploaded, never inside the Wabbajack list. 13,620 files, 2.5 GB. **SWITCHED OFF, never started.** |
| 5c-3 | NV Combat | Fallout 4's combat: how people react to hits, take cover, flank, die; deathclaws (momusdigital, pre-beta; one xNVSE plugin, no .esp) (FO-118) | 0.1.0 | github.com/momusdigital/nv-combat | `2026-12-29\NV.Combat.0.1.0.pre-beta.zip` (4c5be3c79e40b527) | As is. Needs kNVSE, JIP LN, xNVSE 6.3. Its readme: Tale of Two Wastelands "untested". **SWITCHED OFF, never started.** |
| 5c-4 | NV Workshop pieces | The 531 building pieces, `NVWorkshop.esp` and its tables, made on this PC from the person's own Fallout 4 | 0.1.0 | built by NV Workshop's setup program | `2026-12-29\NV.Workshop.0.1.0.zip` (a5bfeed1c6d806d9) | Section 6c. ⚠️ Made of Fallout 4's files: never uploaded, never inside the Wabbajack list. 4,084 files, 0.4 GB, `NVWorkshop.esp` 80ebe494ed288add. **SWITCHED OFF, never started**, its plugin not in the load order. |
| 5c-5 | NV Workshop | Fallout 4's settlement building at 12 places in the Mojave (momusdigital, early beta) (FO-119) | 0.1.0 | github.com/momusdigital/nv-workshop, nexusmods.com/newvegas/mods/101336 | the same zip | As is, without its setup program (that stays in the kit). Needs xNVSE 6.4, JIP LN. **SWITCHED OFF, never started.** |
| 5d | Bridge - NV Destruction settings | **OURS.** NV Destruction's settings with its view shake off for VR | 2027-01-02 | 2.1.0's own ini with one line changed | built | One file, `NVSE\Plugins\NVDestruction.ini`, a copy with `bCollapseShake=0`. Made again from 2.1.0's ini on 2027-01-02. Must sit above NV Destruction. |
| 5e | NV Destruction 2.1.0 | Breakable cover: rounds cut holes in fences, barricades, crates, vehicles; since 2.0 RVs, wrecks, shacks and boarded doors come apart panel by panel (momusdigital; one xNVSE plugin, no .esp) | 2.1.0 | nexusmods.com/newvegas/mods/101160, or its GitHub release | `2027-01-02\NV Destruction 2.1.0 101160 2.1.0 2026-12-23T03-22Z ZORC7CGL.zip` (26cff858f7b60f57, the maker's own digest) | Unpacked as downloaded into its own mod folder, all 7 files identical to the zip. 1.0.0 stays in the list as `NV Destruction`, unticked, to go back to. |
| 6 | TTWVR 2027-01-02 | **KUPOkinz's VR mod** (Tale of Two Realities), the newest version Tefa downloaded 2027-01-02 | 1.3.2h3 (its own meta.ini; files to 2027-01-02) | TTWVR Discord (KUPOkinz; MediaFire) | `2027-01-02\TTWVR (2).zip` (8e8a993fef7ed11b) | Unpacked as downloaded into its own mod folder, all 911 files identical to the zip, ONE LEFT OUT: `NVSE/Plugins/TTWVR/shaders/FalloutNV.exe` (change log, 2027-01-02). Older ones stay in the list, unticked, to go back to: `TTWVR 2026-12-23` (1.3.1h2, never started), `TTWVR 2026-12-21` (1.3h4, the one played until now), `TTWVR` (December 1.2). Our settings in `Bridge - TTWVR settings` still win. Started 2027-01-02 on the pretend headset: loads and plays (change log). |
| 6a | It Never Gets Old - Fast Cores | **OURS (FO-121).** Keeps the game's own thread off a processor's slow cores: TTWVR 1.3.2h3 puts it on one on Intel processors with two kinds of core | 2027-01-02 | `fast-cores/build.bat` in this repo | built | One file, `NVSE\Plugins\ngo_fast_cores.dll` (eba3253db9029cfc). Does nothing on a processor whose cores are all alike. Any place in the list; ours stands above Swaying Trees. |
| 6b | It Never Gets Old - Fresh People List | **OURS (FO-123).** TTWVR 1.3.2h3 can crash on a trip out of a place with people near: it goes on using a list of them that is up to five pictures old. Ours has the list made for every picture | 2027-01-02 | `fresh-people-list/build.bat` in this repo | built | One file, `NVSE\Plugins\ngo_fresh_list.dll` (cef1d6dcec14e375). Does nothing with a TTWVR whose code looks different; its log says which. |
| 6c | It Never Gets Old - No Frame Bridge | **OURS (FO-126).** Sets OFXR-Bridge's own off switch for 32-bit games in this one game, before the VR mod opens the headset: TTWVR switches off the bridge's 64-bit entry only | 2027-01-02 | `no-frame-bridge/build.bat` in this repo | built | One file, `NVSE\Plugins\ngo_no_bridge.dll` (5d44d9c7bc24daeb). Does nothing without the bridge; its log says whether the bridge got in. Any place in the list; ours stands above Fast Cores. |
| 7 | Bridge - Stewie grabbed weight off | **OURS.** One Stewie's Tweaks option off: cures a start crash with TTWVR (FO-003) | 2026-11-14 | this repo, `bridge-mods\` | `our built mods\` | One file, `NVSE\Plugins\Tweaks\INIs\zzBridgeFixes.ini`: `[Tweaks] bEncumbranceIncludesGrabbedItems = 0`. |
| 8 | Console Paste | Copy and paste in the console | 2.3 | nexusmods.com/newvegas/mods/65906 | `Console Paste-65906-2-3-1705873242.zip` (a54c3bedd5b63a77) | As is: `NVSE\Plugins\nvse_console_clipboard.dll`. |
| 9 | Improved Console | Better console: history, scrolling | 3 | nexusmods.com/newvegas/mods/70801 | `Improved Console-70801-3-1702935922.7z` (0e465fb4028c14f2) | As is: `nvse\plugins\improved_console.dll`. |
| 10 | Crash Logger | Writes a readable crash report (`CrashLogger.log` in the game folder) | 5.17a | nexusmods.com/newvegas/mods/82540 | `Crash Logger-82540-5-17a-1773992631.zip` (3bc420b378b37af2) | As is: `nvse\plugins\CrashLogger.dll`. |
| 11 | Mod Limit Fix | Lifts the open-file limit | 7 | nexusmods.com/newvegas/mods/68714 | `MLF 68714 7 2026-09-04T23-57Z H1QaWOgP.7z` (ad1883106a2dbde7) | As is: `NVSE\Plugins\mlf.dll`. |
| 12 | UIO - User Interface Organizer | Keeps different mods' screen additions working together | 2.30 | nexusmods.com/newvegas/mods/57174 | `UIO - User Interface Organizer-57174-2-30-1629600625.7z` (58d274b4fa963092) | As is: `nvse\plugins\ui_organizer.dll`, `uio\`. |
| 13 | kNVSE | Animation system (weapons and people keep their own animations) | 47 | nexusmods.com/newvegas/mods/71336 (release zip from the author's GitHub) | `kNVSE-47-Release.7z` (e265e584ee52926b) | As is: `NVSE\Plugins\kNVSE.dll`. |
| 14 | ActorCause Save Bloat Fix | Stops saves from bloating | 1.0 | nexusmods.com/newvegas/mods/80666 | `ActorCause Save Bloat Fix-80666-1-0-1680643208.zip` (939704472fd63a78) | The archive has a top folder `ActorCause Save Bloat Fix\`: use what is INSIDE it as the mod (`nvse\plugins\ActorCauseSaveBloatFix.dll`). |
| 15 | VATS Lag Fix | Removes a 2-second wait in V.A.T.S. | 1.0 | nexusmods.com/newvegas/mods/84823 | `VATS Lag Fix-84823-1-0-1706985218.zip` (0008fa05ed721a9e) | As is: `NVSE\Plugins\VATSLagFix.dll`. |
| 16 | Fast Weapon Lag Fix | Fixes a hitch with fast-firing weapons | 1.0 | nexusmods.com/newvegas/mods/71973 | `Fast Weapon Lag Fix-71973-1-0-1617537597.zip` (2bb99787d828ed79) | As is: `nvse\plugins\weapon_lag_fix.dll`. |
| 17 | Engine Optimizations | lStewieAl's engine speed-ups (loads and saves quicker) | 1.0 | nexusmods.com/newvegas/mods/80993 | `Engine Optimizations-80993-1-0-1693171685.zip` (a3c2f08b9b5e362f) | As is: `NVSE\Plugins\EngineOptimizations.dll`. |
| 18 | Stewie Tweaks INI | The settings file for the next one. **A SEPARATE download on the same Nexus page (Main files)** | 2.1 | nexusmods.com/newvegas/mods/66347 | `Stewie Tweaks INI-66347-2-1-1562243757.zip` (9e494d981557ae2c) | As is: `nvse\plugins\nvse_stewie_tweaks.ini`. A two-line starter; Stewie fills in all ~4,500 lines on the first start. Without it the game shows a box at start and Stewie's switches itself off, leaving a hook that crashes the game. |
| 19 | Stewie Tweaks | lStewieAl's Tweaks and Engine Fixes: hundreds of switchable fixes | 10.05 | nexusmods.com/newvegas/mods/66347 | `Stewie Tweaks 66347 10.05 2026-10-19T19-03Z ohyF293b.zip` (5142302c0ea8ed08) | As is: `NVSE\plugins\nvse_stewie_tweaks.dll`, `Menus\`, `Textures\`. |
| 20 | NVTF - INI | The settings file for NVTF. **A SEPARATE download on the same page** | 1.06 | nexusmods.com/newvegas/mods/66537 | `NVTF - INI-66537-1-06-1751295478.7z` (7b1a4977ebe57720) | As is: `NVSE\Plugins\NVTF.ini`. Its `bFastExit = 1` stops the game hanging on Quit. |
| 21 | NVTF | New Vegas Tick Fix: timing, stutter, faster loading | 10.61 | nexusmods.com/newvegas/mods/66537 | `NVTF-66537-10-61-1756195258.7z` (61463f4a3ff3134a) | As is: `NVSE\Plugins\NVTF.dll`. |
| 22 | ShowOff INI | The settings file for ShowOff | 1 | nexusmods.com/newvegas/mods/72541 | `ShowOff INI-72541-1-1650847630.7z` (117028dcce80d985) | As is: `nvse\plugins\ShowOffNVSE.ini`. |
| 23 | ShowOff NVSE | Extra script commands and small engine tweaks | 1.84 | nexusmods.com/newvegas/mods/72541 (release zip from the author's GitHub) | `ShowOffNVSE-1.84.zip` (cbf42c1bb315dbdb) | As is: `nvse\plugins\ShowOffNVSE.dll`. |
| 24 | JohnnyGuitar NVSE - All Tweaks Preset | Settings for JohnnyGuitar with every tweak on | 5.28 | nexusmods.com/newvegas/mods/86200 | `JohnnyGuitar NVSE - All Tweaks Preset-86200-5-28-1780388096.7z` (bb31c3b7aa5ffd9a) | As is: `NVSE\Plugins\JohnnyGuitar.ini` (wins over the one inside JohnnyGuitar). |
| 25 | JohnnyGuitar NVSE | Extra script commands and engine fixes | 5.28 | nexusmods.com/newvegas/mods/66927 (release zip from the author's GitHub) | `JohnnyGuitarNVSE-5.28.zip` (5ab249afd70bfbc7) | As is: `nvse\plugins\johnnyguitar.dll`. |
| 26 | JIP LN Settings INI | The settings file for JIP | 56.24 | nexusmods.com/newvegas/mods/58277 | `JIP LN Settings INI-58277-56-24-1691190751.7z` (a178ff8f3f5f83a9) | As is: `nvse\plugins\jip_nvse.ini`. |
| 27 | JIP LN NVSE Plugin | The big script-command pack most mods need | 57.30 | nexusmods.com/newvegas/mods/58277 | `JIP LN NVSE Plugin-58277-57-30-1716662080.7z` (729bfc143bc239c3) | As is: `nvse\plugins\jip_nvse.dll`. |
| 28 | TTW NVSE | TTW's own helper plugin (ROOGNVSE) | 3.3.3b | nexusmods.com/newvegas/mods/77415 | `ROOGNVSE-77415-3-3-3b-1736213734.7z` (87a32a94a61d330e) | As is: `nvse\plugins\ttw_nvse.dll`, `TTW.ini`. |
| - | Utilities_separator | a separator, no files | | | | |
| 29 | Nut Water Overhaul | Clearer, more natural water colours and a new Potomac water texture (Capital Wasteland and Mojave waters) | 1.0.2 | nexusmods.com/newvegas/mods/75995 | `Nut Water Overhaul-75995-1-0-2-1649456990.rar` (25d475b001d94b6d) | A FOMOD with three choices; we took **Scriptrunner** (needs JohnnyGuitar + JIP, both in): files `nvse\plugins\scripts\gl_Nut_Water.txt` (sets water values by name at start) and `textures\water\wastelandwaterpotomac.dds`. NOT the "Plugin" choice: its `NutWater.esp` replaces whole water records with New Vegas-only data and can undo what TTW sets on them. ⚠️ It changes the Potomac's colours, and our water fade recognises the Capital Wasteland's water by its colour (`water_blend.py` SETTINGS fade_types, far_*): if the water line is back, untick this to tell which is at fault; keeping both means measuring the water again with the game running and rebuilding the fade. |
| 30 | TTW DC Flora Overhaul - Forested Edition | Capital Wasteland trees and plants (forested) | Nexus file 1.7 (the folder inside is named 3.3.1) | nexusmods.com/newvegas/mods/71839 | `TTW DC Flora Overhaul Forested Edition-71839-1-7-1670180801.zip` (996168a754c95fc4) | Use what is INSIDE the top folder `TTW DC Flora Overhaul - Forested Edition 3.3.1\` (`Flora Overhaul.esp`, `meshes`, `textures`). Above WFO so its files win. Plugin: `Flora Overhaul.esp`. |
| 31 | Wasteland Flora Overhaul | Vurt's WFO: Mojave trees and plants | 3.85 | nexusmods.com/newvegas/mods/39856 | `Wasteland Flora Overhaul 3.85 39856 3.85 2026-10-23T16-51Z v2JwzjWE.zip` (eb7d0f6ee237b33a) | Use what is INSIDE the top folder `Wasteland Flora Overhaul 3.85\`. Plugin: `Vurt's WFO.esm`. Its optional `WFO-OtherModsCloseLODFix.esp` is NOT in the load order (only for other mods' trees). `Vurt's WFO.override` is an empty marker that makes its archive win; leave it. |
| 32 | NMC Texture Pack for TTW | NMC's Fallout 3 and New Vegas texture packs combined for TTW by TTW's own recipe (built 2026-12-08: four archives, 4.5 GB, `TaleOfTwoWastelands - zNMC01-04.bsa` fingerprints 0678295627cbcdc5, 598e67ef4ee30266, 8b96e97a9057efda, 197137abfb89bf50, plus their empty `.override` markers; no plugin, the archives load because their names start with `TaleOfTwoWastelands`) | FO3 pack LARGE 1.0 + NV pack MEDIUM 1.0 (Parts 1 and 2) + NV "Patch for ALL Sized packs" 1.1 + TTW NMC installer package 1.0 | Fallout 3 Nexus 12056 (FO3 pack); nexusmods.com/newvegas/mods/43135 (NV pack and patch); nexusmods.com/newvegas/mods/67918 (TTW package) | `NMCs Texture Pack LARGE Pack SINGLE FILE FOR NMM -12056-1-0.7z` (c144127a3cc8833f), `NMCs Textures NV MEDIUM Pack Part 1 of 2 FOR NMM-43135-1-0.7z` (6771d3b12f418b41), `NMCs Textures NV MEDIUM Pack Part 2 of 2 FOR NMM -43135-1-0.7z` (9fc10d50d8160a91), `NMC New Vegas Patch for ALL Sized packs-43135-1-1-1566493738.7z` (4d2f252eb219da63), `TTW NMC Intaller Package-67918-1-0-1574596106.7z` (41063f55c0da8b77) | See section 3b. Below the flora mods (their ground textures win), above YUP TTW. |
| 33 | YUP TTW | The unofficial bug-fix patch, TTW version | 13.9.1 | mod.pub (TTW's own site, next to the TTW installer) | `YUPTTW 13.9.1-133-3.4.0-2026.05.09-[mod.pub].7z` (c9275a192e1fc1cc) | As is. Plugin: `YUPTTW.esm`. |
| 34 | Tale of Two Wastelands | TTW itself (the installer's output) | 3.4 | section 1 | section 1 | The installer writes straight into this mod folder. |

## 3. Our own mods: how each is made

All commands are run from this repo's folder in Git Bash. The tools read the game's or the other mod's files and never
change them; they write new files only.

**TTW VR main menu picture**
```
python tools/poster_vintage.py "<kit>/modlist it never gets old 2026-12-08.png" "<kit>/modlist it never gets old 2026-12-08 vintage.png"
python tools/menu_picture.py "<kit>/modlist it never gets old 2026-12-08 vintage.png" "C:/Modlists/TTW VR/mods/TTW VR main menu picture/textures/interface/main/main_background.dds"
```
Tefa's sharp poster `modlist it never gets old 2026-12-08.png` (kit; 1672 x 941) given a gentle worn, vintage look by `tools/poster_vintage.py` (Tefa 2026-12-08: "could you make that worn and vintage instead? the other one is a bit over the top and blurry"; seed 1958; every strength is a named number in the tool), then resized whole to a 1920 x 1080 DDS. One file. The scan-line poster `never gets old (menu) 2026-12-08.png` it replaces stays in the kit. (Replaced 2026-12-08 on Tefa's word; the first poster `never get sol.png` and the old DDS `main_background.dds.before-2026-12-08` stay in the kit.)

**Mod Organizer's start-up picture** (not a mod: a file in the list's own folder): Tefa's banner `MO2 pic 2026-12-08.png` (kit; 2048 x 768 with a see-through background) scaled to 1024 x 384, kept see-through, saved as `C:/Modlists/TTW VR/Splash.png` (the old one: `MO2 Splash.png.before-2026-12-08` in the kit):
```
python -c "from PIL import Image; Image.open(r'<kit>/MO2 pic 2026-12-08.png').resize((1024, 384), Image.LANCZOS).save(r'C:/Modlists/TTW VR/Splash.png')"
```

**Bridge - Stewie grabbed weight off:** copy `bridge-mods/Bridge - Stewie grabbed weight off` as it is into `mods\`.
Why: `modding-notes/2026-11-14-the-rung-5-crash-is-stewie-s-grabbed-weight-hook.md`.

**Bridge - smooth sky** (needs Vanilla Plus Tonemapper installed first):
```
for f in ISHDRBLENDINSHADER ISHDRBLENDINSHADERCIN ISHDRBLENDINSHADERCINAM; do
  python tools/dither_pso.py "C:/Modlists/TTW VR/mods/Vanilla Plus Tonemapper/Shaders/Loose/$f.pso" \
    "C:/Modlists/TTW VR/mods/Bridge - smooth sky/Shaders/Loose/$f.pso" 2.5
done
```
Strength 2.5 (1.25 colour levels each way): Tefa's pick on 2026-11-19 (*"this is a whole lot better!"*); 1.0 was not
enough. The `.vso` files are not copied (Vanilla Plus Tonemapper's own are used). Background:
`modding-notes/2026-11-19-what-test-a-does-differently-the-water-line-the-sky-rings.md`, `...2026-11-20c-sky-...md`.
⚠️ These three files are changed copies of Vanilla Plus Tonemapper's: fine for us, but sharing them needs its author's
permission or a patcher that changes the user's own copy (board row FO-020).

**Bridge - water fades into the far look** (needs Shader Loader):
```
python tools/water_blend.py --unpack "C:/Steam/steamapps/common/Fallout New Vegas/Data/Shaders/shaderpackage019.sdp" <temp>/game-water
python tools/water_blend.py <temp>/game-water "C:/Modlists/TTW VR/mods/Bridge - water fades into the far look/Shaders/Loose"
python tools/water_seam.py  <temp>/game-water "C:/Modlists/TTW VR/mods/Bridge - water fades into the far look/Shaders/Loose"
```
Result: 30 changed near-water pixel shaders (`WATER000-032.pso` except 011, 016, 028, which lack what the far look
needs and stay the game's own; 033/034 are the far water itself; 036/037 are not lake water) plus `WATER000.vso` (the
far water's tiles grown 64 units on all sides to close the crack). Settings: fade from 5120 to 8192 units; only the
Capital Wasteland's own water types fade. Package **019** must be used as the source: it is the ps_3_0 set the tools can change; package 013 is ps_2_x, which
they cannot. The GAME itself runs package 13 on this PC's card (RendererInfo.txt: RenderPath BSSM_SV_2_A, Shader
Package 13, also with `bAllow30Shaders=1`, 2026-12-08 00:10) and Shader Loader loads our ps_3_0 files over it: the
same mix the old list ran when the water fix was verified live (2026-11-20).
Background: `modding-notes/2026-11-20b-the-water-line-cured.md`. Never commit the unpacked game shaders.

**3b. NMC Texture Pack for TTW (TTW's own recipe, run with TTW's installer)**

The package's page asks for the LARGE packs, but its recipe (`TTW NMC.mpi`, unpacked and read 2026-12-08) copies
2,775 textures and meshes BY NAME (253 from the FO3 pack, 2,522 from the NV pack; sizes are never checked), patches
two oversized rock LOD textures from data inside the package, and writes four archives
`TaleOfTwoWastelands - zNMC01-04.bsa` plus their `.override` markers. Checked before running: all 2,775 files are in
our FO3 LARGE + NV MEDIUM set, and its five start checks pass `[verified-numerically 2026-12-08]`. Needs 9 GB free.
1. Unpack the FO3 pack; its folder `NMCs Texture Pack (LARGE)` (holds `Textures` only) is the FO3 source.
2. Unpack NV Part 1 and Part 2 into ONE folder (the contents of their `NMCsTexPack_MEDIUM_Pt_1` / `_Pt_2` folders,
   Part 2 over Part 1), then the patch's `Data` contents over it: that folder (`Textures` + `meshes`) is the NV source.
   Our work folder: `C:\Modlists\_nmc-work\` (`raw-fo3\NMCs Texture Pack (LARGE)` and `fnv`).
3. Put `TTW NMC.mpi` in the TTW installer folder (`C:\TTW install`), start `TTW Install.exe`, pick the NMC package,
   give the two sources, and as the destination a new Mod Organizer mod folder
   `C:\Modlists\TTW VR\mods\NMC Texture Pack for TTW`; Install. The installer has no command-line mode: clicked by hand.
4. Mod Organizer: F5, tick it, place it per section 2.

## 4. Settings changed (profile `TTW VR`, its own INIs since `LocalSettings=true`)

Files in `C:\Modlists\TTW VR\profiles\TTW VR\`. Scripts: `tools/ttw_vr_profile_inis.py` (the first three rows).

| File | Setting | Value | Why |
| --- | --- | --- | --- |
| falloutcustom.ini | Best of Times' whole block (Audio, BackgroundLoad, Controls, Display, General, Grass, Water, BlurShaderHDR, BlurShader, PipBoy) | as in `tools/ttw_vr_profile_inis.py` | Best of Times' guide; includes `bUseBlurShader=0` (no screen blur, our VR rule) |
| fallout.ini + falloutprefs.ini | `[General] SLocalSavePath` | `Saves\TTW VR\` | own save folder, apart from any other setup |
| fallout.ini + falloutprefs.ini | `[Audio] fDefaultMusicVolume`, `fMainMenuMusicVolume` | 0 | music off (standing rule) |
| fallout.ini + falloutprefs.ini | `[Display] bAllow30Shaders` | 0 (as the game and Begin Again have it) | Set to 1 on 2026-12-07 in the belief the water fix needed it; the 00:10 start on 2026-12-08 showed the game still picks shader package 13 on this card with it on, so it does nothing here: back to 0 on 2026-12-08. |

Mod Organizer: `ModOrganizer.ini` selected profile = `TTW VR`. Earlier profile files backed up as
`*.bak-2026-12-07-flora` before the flora mods went in.

## 5. Load order (plugins.txt = loadorder.txt)

```
FalloutNV.esm, DeadMoney.esm, HonestHearts.esm, OldWorldBlues.esm, LonesomeRoad.esm, GunRunnersArsenal.esm,
Fallout3.esm, Anchorage.esm, ThePitt.esm, BrokenSteel.esm, PointLookout.esm, Zeta.esm, CaravanPack.esm,
ClassicPack.esm, MercenaryPack.esm, TribalPack.esm, TaleOfTwoWastelands.esm, YUPTTW.esm,
Vurt's WFO.esm, Flora Overhaul.esp, (the LOD plugins), Titans of The New West.esp
```
Every other mod is plugins and files only (no .esp/.esm).

**The end of the order since 2026-12-28:** ... YUPTTW.esm, Wasted Return of LOD.esm, Vurt's WFO.esm, Skylines_Exteriors.esm, MojaveMountainRanges LOD.esm, SSTMojaveMountains.esm, Flora
Overhaul.esp, Wasted LOD rocks.esp, Wasted Mojave Rock LOD.esp, TTW Fallout 3 LOD.esp, VNV LOD Plugins.esp, HighPriorityLOD.esp, HighPriorityLOD_TTW.esp, It Never Gets Old - Mojave
Mountains.esp, Titans of The New West.esp (and in `TTW VR - MCP` It Never Gets Old - Core Rules.esp, last).

**The game goes by the DATES of the plugin files, not by these lists** `[measured 2026-12-28]`. Mod Organizer dates them 2000-01-01, -02, -03 ... in the list's order, and when it starts it may read
the order back from the dates. The profiles share the files, so adding plugins in one profile's list only can shuffle the other: four new plugins put Core Rules into the middle of the
test profile. After adding a plugin by hand: write both profiles AND date the files (`install.py`, `dates` and `same_order`), with every plugin in the same order in both.

## 6. Putting it all back from nothing, step by step

1. Steam: install Fallout 3 GOTY and Fallout: New Vegas. Start each once to the main menu, quit. Back up any saves
   from `Documents\My Games\Fallout3` / `FalloutNV` first if they exist.
2. Unpack the TTW installer to `C:\TTW install`. Unpack Mod Organizer 2.5.2 to `C:\Modlists\TTW VR`, start it,
   make a portable instance, game = TTW / New Vegas, path = the New Vegas folder. Make profile `TTW VR`, tick
   "use profile-specific game INI files".
3. Run the TTW installer: source paths = the two Steam folders, output = `C:\Modlists\TTW VR\mods\Tale of Two Wastelands`.
   Wait (it builds about 18 GB). Press F5 in Mod Organizer; tick the new mod.
4. Game folder: unpack xNVSE 6.4.9 into it (the four files of section 1). Copy `FNVpatch.exe` from the 4GB Patcher
   archive into it and run it once (it leaves `FalloutNV_backup.exe`).
5. In Mod Organizer, install every archive of section 2 (Install a new mod from an archive, the box icon), with the
   exact name of the "Mod Organizer name" column; where the notes say "use what is INSIDE the top folder", pick that
   folder as the data folder in the install box. Or run `python tools/ttw_vr_install_mods.py` (archives in Downloads,
   see its PLAN list) for the basics, then add Shader Loader, Vanilla Plus Tonemapper and the two flora mods by hand.
6. Build our own four mods (section 3) into `mods\`.
7. Put the mods in the section 2 order. ⚠️ Mod Organizer's left pane shows it UPSIDE DOWN compared with the table:
   there the LOWEST mod wins, so the table's #1 goes at the bottom of the left pane and #32 at the top. Tick all. In the right pane (Plugins) tick the plugins and match section 5.
8. Run `python tools/ttw_vr_profile_inis.py` (section 4).
9. Quest 3: Virtual Desktop, Streaming settings > Forward Tracking Data on. Stand up straight, open Virtual Desktop,
   start the game from Mod Organizer (`nvse_loader` is not needed with the 4GB patch). In game: both arms out, hold
   both triggers until it buzzes (height). Controls: `docs/ttwvr-controls.md`.
10. If it crashes: `CrashLogger.log` and `nvse.log` in the game folder; Stewie's and NVTF's settings boxes mean their
    INI mod (rows 18, 20) is missing.

## 6b. The far view (LOD): GENERATED 2026-12-08, NOT YET SEEN IN THE HEADSET (started 2026-12-08, Tefa: *"please do the far horizon work ... something that
can be made into a separate mod/folder that overwrites his files once we pack all what we are doing here into a
wabbajack modlist"*)

**What TTWVR already does** (read from its plugin, December release): no far-view models or textures of its own.
Its "LOD work" is distance settings in its VR Settings menu, applied while the game runs (Object Fade 15, Actor Fade
15, Item Fade 15, Grass Fade 11, Tree LOD Fade 40 = `fTreeLoadDistance`, Object LOD Fade 50 = `fBlockLoadDistanceLow`,
Land Quality 150 = `fSplitDistanceMult`, a Terrain LOD switch), and its ray tracing reads the distant land the game
draws. So our generated far view clashes with none of his files; his menu decides how far out it shows.
`[inferred-static]` from the plugin's own text; to see in the game.

**Whose far view is it? Compared 2026-12-28** (Tefa: *"can you tell the difference between the LOD and far away horizon for
KUPO's own vr mod, and the one we have installed that is SpringHeelJon's ... who's is better?"*). Counted on disk, game off
`[measured]`; nobody has compared them side by side in the headset.

| far-view files (`landscape\lod`) | files | size |
| --- | --- | --- |
| TTWVR 1.3h4 (KUPOkinz) | 0 | none, loose or in its data pack `TTWVR.dat` (19 files, no land): with only his mod you see the far view Tale of Two Wastelands brings, drawn at the game's highest distances (below) |
| Tale of Two Wastelands itself | 20,820 | 1.45 GB (land 0.86, objects and trees 0.59) |
| Begin Again 6.1.0 (SpringHeelJon), sizes from his list file | 4 archives | 4.0 GB: land 0.91, object models 2.44, object pictures 0.66; NOT installed here (Tefa wore it on rung 3, 2026-11-13) |
| ours, `TTW VR LOD - Terrain` + `- Objects`, made 2026-12-08 | 50,304 | 6.14 GB (land 2.89, objects and trees 3.25) |

Detail per world (`tools/far_view_compare.py`, plain = the game + Tale of Two Wastelands) `[measured 2026-12-28]`:

| | Capital Wasteland: plain / ours | Mojave: plain / ours |
| --- | --- | --- |
| land pictures, nearest far ring, longest side | 256 / 512 | 256 / 512 |
| land models, points in that ring | 0.99 / 3.13 million | 1.13 / 1.50 million |
| buildings, rocks, trees, points | 2.35 / 6.30 million | 2.31 / 5.82 million |
| their picture sheet, longest side | 2048 / 8192 | 2048 / 8192 |

**What KUPOkinz's mod does do (Tefa 2026-12-28: *"Kupo's latest patch has more Lod and far away stuff than plain"*):** it sets the distances
to the game's own Very High level (`veryhigh.ini`: objects, actors 15, far trees 40000, far objects 50000, land 1.5) and grass to 11200, so more
shows far away than at the game's default or High level. The numbers are the same in his 1 December and 1.3h4 versions `[inferred-static]`. New in 1.3h4: a second,
much shorter list (far objects 25000, far trees and grass 0, land 0.75), read only when the mod finds itself on a Steam Frame alone
(`TTWVR.dll` 0x1004F0D1 compares with 2, named "Steam Frame standalone"); our log says `Running on: Windows PC`, so not here.
1.3.1h2 came later the same evening (section 7, FO-117); its far-view distances were not looked at.

**SpringHeelJon's opened and compared, 2026-12-28 evening** (Tefa downloaded both files, "Begin Again Object LOD" and "Begin Again Terrain LOD" 6.0; same hash
as in his list) `[measured]`. "Spots" = squares of 1024 units with a far building, rock or tree on them (`tools/far_view_places.py`):

| | Capital Wasteland: ours / his | Mojave: ours / his |
| --- | --- | --- |
| land pictures, nearest far ring | 512 / 256 | 512 / 256 |
| land models, points in that ring | 3.13 / 3.19 million | 1.50 / 1.52 million |
| buildings, rocks, trees, points | 6.30 / 8.53 million | 5.82 / 8.11 million |
| longest side of their picture sheets | 8192 / 4096 (he has more sheets) | 8192 / 4096 (he has more sheets) |
| spots with something on them | 46,138 / 46,111 (45,481 the same) | 40,691 / 49,764 (40,360 the same) |

- **Capital Wasteland:** the same places are filled; his things have about a third more points, our land is twice as sharp.
- **Mojave: his has more.** 9,404 spots where ours has nothing, spread over the whole map, some with mountains up to 12,600 units (about 175 m) high, the tallest round
  cell -31,26. Not a fault in ours: his list has mods that ADD scenery and ours does not. On in his profile: Mojave Mountain Ranges (Nexus 95940), Mojave Mountains (95819),
  Mojave Skylines - Exteriors (91853, its page: fills the empty far areas between the separate worlds). Split the same evening, once the mods were here `[measured]`: Mountain Ranges
  accounts for 982 of the 9,404 spots and Skylines for 314; the other 8,108 come from something else in his list, mostly low things with few points (middle: 504 units
  high, 14 points), so probably more trees and rocks `[hypothesis]`; 973 of the 1,231 tallest spots (over 2,000 units) are among those too, source unknown.
- **Mojave Mountains is not in those counts at all:** its 63 mountains round the edge of the map are not in his far-view files; they are "imposters", shown by the game itself.

**How the mountain mods work, and their clash (FO-116, read from the plugins 2026-12-28)** `[measured]`:
- Mountain Ranges 1.0 (73 things round Mount Charleston) and Mojave Mountains 1.02 (63) each make a region with an imposter list and add it to the region list of all 16,384
  Mojave cells. No land is changed by either, nor by Skylines (250 things moved, 359 added, 60 cells). Masters: FalloutNV.esm only.
- The last plugin to load wins a cell whole. So with both on only ONE set of mountains shows, and 357 cells lose YUPTTW's and TTW's fix of one flag field, 4 cells their
  water type; Vurt's WFO wins 1,453 of the cells, so loaded after them it hides the mountains there. His list has a merge plugin of its own for this.
- Corrected later the same evening, with the "LOD Files" here `[measured]`: Mountain Ranges' LOD plugin places the same 73 things in the same spots as its main plugin, but as
  far-view things, so xLODGen bakes them and they need no region. Only ONE of its two plugins may be on (both = everything drawn twice): ours is the LOD one, the main
  download is not needed.
- That leaves one mod that needs its region in the cells, Mojave Mountains. Loaded after every plugin that changes those cells it undoes something real in only 12 of the
  16,384 (7 of Vurt's map regions, 4 water types, 1 region YUPTTW took out); the 357 cells above differ only in unused bits.
- FIX: `tools/mojave_mountains/build_patch.py` makes a tiny plugin of ours, last of the world plugins: those 12 cells as they were plus the mountains' region, and the world
  record as it wins now plus the wider south edge Mojave Mountains needs. It reads the result back and compares.
- Skylines goes BELOW Decent LOD Kit 1.12, which brings its own versions of eight of Skylines' models and the same files for the rest it shares.
- Whether TTWVR draws imposters at all in the headset: not known, first thing to look at in the game.
- Files: Mountain Ranges needs its "LOD Files" too (far models); "Alternate Meshes" and the Decent LOD Kit's Skylines patch are not needed (same files, or one light).

**INSTALLED 2026-12-28 evening, both profiles (FO-116). Not started in the game yet.** Downloads kept in the kit, `2026-12-28 mountains`; Defender found nothing in them.

| Mod Organizer name | Made by | Version | Nexus (newvegas) | File (fingerprint) | Notes |
| --- | --- | --- | --- | --- | --- |
| Mojave Mountain Ranges | Gerald | 1.1 LOD | 95940, "LOD Files" | `Mojave Mountain Ranges LOD Files-95940-1-1LOD-1771430766.rar` (a18e39e1c588406f) | As is. NOT the main file beside it (everything twice). Plugin `MojaveMountainRanges LOD.esm` |
| Mojave Mountains | Spifferino | 1.02 | 95819 | `Mojave Mountains 95819 1.02 2026-07-30T21-01Z 8qL7ZTI4.zip` (3b6775d618bb7fdc) | As is, its four preview pictures (.png) left out. Plugin `SSTMojaveMountains.esm`, after every plugin that changes Mojave cells |
| Mojave Skylines - Exteriors | FireKahuna | 2.2 | 91853 | `Mojave Skylines - Exteriors-91853-2-2-1756650122.zip` (935083c224c1fdca) | As is, BELOW Decent LOD Kit. Plugin `Skylines_Exteriors.esm` |
| It Never Gets Old - Mojave Mountains Patch | **OURS** | 2026-12-28 | `tools/mojave_mountains/build_patch.py` | plugin `It Never Gets Old - Mojave Mountains.esp`, 2,203 bytes | After `HighPriorityLOD_TTW.esp`. Make it again when a plugin that changes Mojave cells comes or goes |
| TTW VR LOD - Objects - Mojave Mountains | **OURS**, by xLODGen 132 | 2026-12-28 | run 2 below, only `WastelandNV` ticked | 506 files, 787 MB | Right above `TTW VR LOD - Objects` |

- Put in by `tools/mojave_mountains/install.py` (`mods`, then `profiles`; copies of the profile files: `*.bak-2026-12-28-mountains`). To take it all out: untick the five mods.
- The run: December's settings, `High Priority Core` and both old far-view mods unticked during it, 1 minute, no errors; the same 7 notes about tree pictures as in December. No land
  run: none of the three changes land.
- Old against new `[measured]`: every old file has a new one and 16 far models are new; 40,684 of the 40,691 filled spots are still filled, 785 are new, all round Mount Charleston, up to
  12,590 units high; points 5.82 -> 5.96 million (+2.5 %) for the whole Mojave.
- What the game sees through Mod Organizer, both profiles, twice each `[measured]`: every plugin on and in the right order, the new far view on top.

- So Tefa's memory of 2026-11-13 (*"i do remember it having more stuff and buildings"*) fits for the Mojave.
- The 4-pixel land pictures at our edges are the unpainted land outside the map; his are his smallest size (128) in exactly the same 2,896 + 316 places.
- To get the same: those mods in our list, then the objects run of xLODGen again (5 minutes in December) `[inferred-static]`; not decided.

What is installed is OURS, not SpringHeelJon's: made with xLODGen from our own list, from the resource mods of the Viva New
Vegas guide plus three that his list pointed us to. His was made for his trees and his merged world, so with ours the far
trees would not match the near ones. How far out any of them shows is set by TTWVR's own VR Settings menu.

**The recipe:** the Viva New Vegas LOD guide (vivanewvegas.moddinglinked.com/lod.html; Best of Times' FAQ points to
it), with its "If you are using Tale of Two Wastelands" changes. Read 2026-12-08; its exact per-level numbers are
pictures on that page, to be copied by hand.

**Shaped for the Wabbajack list:** all of it under one separator `LOD`: the downloaded resource mods (Wabbajack fetches
them from Nexus) and our two generated outputs as separate mods, `TTW VR LOD - Terrain` and `TTW VR LOD - Objects`,
at the very top of the order (they must win over everything, NMC included, or the far view breaks). Our outputs are
the only generated files; Wabbajack carries them inside the list.

Downloads (Nexus newvegas IDs; "hide" = untick that plugin, do not delete):
- Runtime: LOD Fixes and Improvements - NVSE (84171), main file + its INI file.
- Resources, in this order: Much Needed LOD (64805; hide MuchNeededLOD.esp and its `meshes\effects`), Much Needed LOD
  fixed rocks color (81524), LOD Additions and Improvements (61206; hide tmzLODadditions.esp), FNV LOD Supplementation
  (72099; + optional Overpasses), TCM's LOD Overhaul (70155), More LODs Additions and fixes (81751), Curated Rock LOD
  (97376), Different LOD mods little tweaks and additions (81981), LODIFY (84165; + optional "FNV Wall_SoGB Editon";
  hide TTWLods.esp and LODIFY_FNV.esp), Decent LOD Kit (88979; hide its esp), TTW Fallout 3 LOD (90327; keep its esp),
  Physically Based LOD (93393), Nuclear LOD (88902; "Nuclear Core" only), VNV LOD Guide Plugins Merge (79358), High
  Priority LOD (88898; "High Priority Core - without NVMIM" + "High Priority LOD - TTW").
- TTW additions: Wasted LOD - Cliffs of DC (79734), Sqeps Random TTW LOD Hub - RubbleBlockade LOD Fixed (94042).
  FNVLODGen Resources (58562) NOT used with TTW.
- **Left out on purpose:** the guide's tree packs for the ORIGINAL trees ("Nuclear Trees - Vanilla", "High Priority
  Trees - Vanilla", TreeLOD_Vanilla.esp): our two flora mods carry their own far-view trees (Vurt's WFO archive has a
  `lodgen` folder and about 180 `_lod` textures; the Forested Edition has 9 `_lod.nif` tree models)
  `[inferred-static]`, and the vanilla packs would put the original trees back in the distance. LOD Flicker Fix: it
  smudged the far view in VR (FO-001).
- Tool: xLODGen (sheson, the stepmodifications.org forum topic "xLODGen - Terrain LOD beta ... for FNV, FO3 ...";
  at least version 130). NOT the old FNVLODGen from Nexus (the guide: out of date, broken tree LOD).

Plugins that stay on (end of the load order): TTW Fallout 3 LOD.esp, VNV LOD Plugins.esp, HighPriorityLOD.esp,
HighPriorityLOD_TTW.esp. The guide's INI lines ([TerrainManager] fBlockLoadDistanceLow=30000, fBlockLoadDistance=130000;
[SpeedTree] bForceFullLOD=1): TTWVR sets fBlockLoadDistanceLow itself from its menu, so which wins is to be seen.

**Begin Again 6.1.0 compared (2026-12-08).** Its Wabbajack file (713,811,597 bytes, from Wabbajack's public catalogue,
`authored-files.wabbajack.org`) is kept in the kit: `D:\TTW VR install kit\Begin Again 6.1.0\Begin Again.wabbajack`.
885 downloads, 638 mod folders, 619 on in its profile. SpringHeelJon's own pieces: from his Nexus page (newvegas 79547)
"Begin Again Configs" (7 MB, INI settings for many mods), "Begin Again Object LOD" (1.5 GB) and "Begin Again Terrain LOD"
(0.3 GB); built inside the list: Worldspace Merge, Armor Merge, Weapon Configs, Conflict Resolution Patch, "BA Weathers".
- **His ready-made far view does not fit ours:** it was generated for his trees (Desolation Flora, Wasted Pines,
  Nuclear Trees and their patches, palm tree mods) and his Worldspace Merge; we use Vurt's WFO and the Forested Edition
  and no merge. So we generate our own, as planned. His list uses no NMC pack.
- **LOD resources he has that we do not:** Wasted LOD - Cliffs of Mojave (83316), Red Rocket - LOD Improved (88762),
  Wasted Return of LOD TTW (90147: Megaton and Paradise Falls show the world outside); worth adding before generating.
  Not taken: LOD Flicker Fix (smudges in VR, FO-001), Decent LOD Kit -- Skylines patch (needs Mojave Skylines).
- He also uses Nut Water Overhaul (as we now do) and Weathers Revised (his BA Weathers builds on it).
- Using any of his own files in our Wabbajack list needs his permission.

**Installed 2026-12-08** (all 22 resource mods, from Tefa's downloads, by a script that picks each archive's real root
and hides the guide's plugins as `.mohidden`; versions and IDs are in each mod's meta.ini): under separator `LOD`, in
the guide's order, BELOW `World look` (Vurt's WFO, the Forested Edition, Nut Water: their own far trees must win over
FNV LOD Supplementation's original-tree pictures) and ABOVE NMC (the guide: texture packs must not cover LOD files).
Plugins on, at the end of the load order: Wasted LOD rocks.esp, TTW Fallout 3 LOD.esp, VNV LOD Plugins.esp,
HighPriorityLOD.esp, HighPriorityLOD_TTW.esp. Profile files backed up as `*.bak-2026-12-08-lod`.

**Added the same night (Begin Again uses them):** Wasted LOD - Cliffs of Mojave 1.0 (83316, `Version 1.0-83316-1-0-1696325110.zip`, plugin Wasted Mojave Rock LOD.esp after Wasted LOD rocks.esp), Red Rocket - LOD Improved 2.0 (88762, root folder `Red Rocket`), Wasted Return of LOD TTW 1.0 "Maine version" (90147, `Wasted Return of LOD.esm`, loaded right after YUPTTW.esm as Begin Again does: Megaton and Paradise Falls show the world outside). All three sit above Wasted LOD - Cliffs of DC in the `LOD` group. Every LOD download (and xLODGen) is copied to `D:\TTW VR install kit\2026-12-08 LOD resources\`.

**xLODGen 132** (Tefa's download `xLODGen.132.7z`) unpacked to `C:\Modlists\TTW VR\tools\xLODGen`, added to Mod
Organizer's programs as `xLODGen`: `xLODGenx64.exe -FNV -o:"C:\Modlists\_lodgen-output"` (backup
`ModOrganizer.ini.bak-2026-12-08-xlodgen`). Output goes to that empty folder, never the game.

**Generation settings** (copied from the guide's five pictures, 2026-12-08). Before: untick the mod "High Priority Core
- without NVMIM" (the guide; done 2026-12-08, tick it again after). Start xLODGen from Mod Organizer's program list;
right-click the worldspace list > Select All.
- Run 1, terrain only (Objects LOD and Trees LOD off, Terrain LOD on). Per level ("Settings for"):

  | Level | Quality | Max vertices | Optimize unseen | Diffuse size | Normal size |
  | --- | --- | --- | --- | --- | --- |
  | LOD4 | 10 | 32767 | off | 512 | 512 |
  | LOD8 | 15 | 32767 | on | 256 | 256 |
  | LOD16 | 20 | 32767 | on | 256 | 256 |
  | LOD32 | 25 | 32767 | on | 256 | 256 |

  All levels: Build meshes, Protect borders and Hide quads (LOD4 shows both ticked), Build diffuse DXT1 + MipMap,
  brightness 0, contrast 0, gamma 1.00; Build normal DXT5 + MipMap + Raise steepness; Bake normal-maps and Bake
  specular on; vertex colour intensity 1.00; default size diffuse 4, normal 4; Height maps off.
  Output into a new mod `TTW VR LOD - Terrain` (its `meshes` and `textures`), empty the output folder.
- Run 2, objects and trees (Terrain LOD off): Objects LOD on, Build atlas, atlas 8192 x 8192, max texture size 2048,
  UV range 1.0, alpha threshold 128, compression diffuse DXT5, normal DXT5, Keep specular on (spec BC5), no vertex
  colours off, no tangents off, allow double sided off. Trees LOD on, LOD brightness 0, diffuse DXT5, Generate as
  objects LOD off, Normal off. Occlusion off. Output into a new mod `TTW VR LOD - Objects`.
- Both output mods go at the very TOP of Mod Organizer's order (win over everything).

**GENERATED 2026-12-08 morning (Claude ran both runs without clicks: `tools/xlodgen/`, settings read back level by
level before each Generate; all 55 worldspaces the list offers, Capital Wasteland and the Mojave included):**
- Run 1 terrain: 30 min, "LOD generation done", 47,979 files, 3.0 GB, into mod `TTW VR LOD - Terrain`. 4 warnings, all
  one missing original ground picture (`BurntGround01`; xLODGen used `dirtwasteland01` instead).
- Run 2 objects + trees: 5 min, done, 2,327 files, 3.3 GB, into mod `TTW VR LOD - Objects`. No errors. 440 notes: the
  Forested Edition's 6 tree types (`VurtsTreeDead02-05`, `VurtsTreeWastelandEvergreen03/04`) have no flat tree
  picture, but they went into the far view through their own `_lod.nif` models (their textures appear in the objects
  pass, with flat normal maps) `[inferred-static]`; Point Lookout's `DLC04Tree01` has no far version at all, as in the
  plain game (the guide's vanilla tree pack, left out on purpose, would add it).
- The two mods share no file. Both at the very top of the order; High Priority Core ticked again and
  `HighPriorityLOD.esp` back in the load order before `HighPriorityLOD_TTW.esp` (backups `*.bak-2026-12-08-lodgen`).
- Both logs kept in the kit: `2026-12-08 LOD resources\xLODGen terrain run 2026-12-08.log` and
  `...\xLODGen objects+trees run 2026-12-08.log`.
- Marked for Wabbajack (`WABBAJACK_NOMATCH_INCLUDE`, `tools/wabbajack_mark_ours.py`): see `docs/wabbajack-packing.md`.
- NOT SEEN IN THE GAME YET. Next: the headset look.

## 6c. The parts made from Fallout 4 (NV Combat, NV Workshop; FO-118, FO-119)

Both mods ship no Fallout 4 file: a setup program of theirs makes the parts on the person's PC from their own Fallout 4. That
game has to be installed only while they are made. Neither program may be pointed at Steam's plain New Vegas for our list:

1. Fallout 4 installed from Steam (today's version is fine for both; 34 GB). The three downloads in the kit, `2026-12-29`.
2. `python tools/fo4_mods/install.py plugins`: unpacks both mods, makes our settings mod, adds the list lines, all OFF, in `TTW VR`
   and `TTW VR - MCP` (copies of the lists: `*.bak-2026-12-29-fo4mods`).
3. The game's side, two folders of links and one archive (why: the note of 2026-12-29, "What Two Wastelands broke"):
   `python tools/fo4_mods/game_view.py make C:/Modlists/_fo4-mods-work/game`, `... game_view.py mixed C:/Modlists/_fo4-mods-work/game-pieces`,
   `python tools/fo4_mods/people_archive.py C:/Modlists/_fo4-mods-work/game C:/Modlists/_fo4-mods-work/game-people/Data`.
4. Both setup programs unpacked into `C:/Modlists/_fo4-mods-work/builder` and `.../setup`, then `python tools/fo4_mods/build_parts.py`.
5. `python tools/fo4_mods/install.py built "NV Combat Animations" <folder>` and the same for `"NV Workshop pieces"`; `install.py check`. Before that, `check_parts.py <folder>` looks the build over.
6. `game_view.py drop` on `game` and on `game-pieces`, then the work folder may go. The builds' logs are in the kit, `2026-12-29\build logs`. Fallout 4 may be uninstalled again; the pieces stay.

**Make NV Workshop's pieces again** when a world mod is added or removed (it reads what lies around in its 12 places from the load order).
To switch on: tick all five mods; `NVWorkshop.esp` in the right-hand list, before `It Never Gets Old - Core Rules.esp`.
To take out: untick the five. Saves made with NV Workshop on lose what was built when it is off.

## 7. Change log (newest first; one line per change, the same session)

- 2027-01-02, afternoon: **a new add-on of ours, `It Never Gets Old - No Frame Bridge`**, both profiles (FO-126; Tefa: *"11 yes please"*). Test profile: a real 90 at RobberCamp with the bridge's tray program on; Tefa's profile started to the main menu: the bridge stayed out there too.
  Copies: `modlist.txt.bak-2027-01-02d` in both profiles. Numbers: section 6 of the note below.
- 2027-01-02, midday: **NV Destruction 2.1.0 in (1.0.0 unticked), and two new add-ons of ours, `It Never Gets Old - Fast Cores` and `- Fresh People List`**, both profiles (FO-117, FO-121, FO-123). Started twice on the pretend headset; what was seen and measured:
  `modding-notes/2027-01-02-ttwvr-1-3-2h3-first-starts.md`. Copies: `modlist.txt.bak-2027-01-02b` and `c` in both profiles, the old settings file in the kit (`2027-01-02`).
- 2027-01-02: **TTWVR 1.3.2 Hotfix 3 put in as its own mod `TTWVR 2027-01-02` and SWITCHED ON in both profiles** (FO-117; Tefa: *"please install it on our existing build"*); 1.3h4 and 1.3.1h2 unticked, kept. First start the same day: the next lines.
  `TTWVR (2).zip`, 388,723,247 bytes, sha256 8e8a993fef7ed11b (another file than the one of 2026-12-28 with the same name). Windows' scanner finds nothing in the zip, nor in the new
  `shaders/FalloutNV.exe` scanned by itself (102,912 bytes, 097342050f571559) `[measured]`; that one file is still LEFT OUT, by the rule of 2026-12-28, until Tefa says otherwise: without it "the game compiles TTWVR's copies
  of its shaders itself" `[inferred-static]`, so a longer start or hitches. Against 1.3h4: 110 files added (all but two are gore and wound models and pictures), none gone, 16 changed (`TTWVR.dll` 20 -> 29 MB, `TTWVR.dat`, the DXVK file, the three
  `ttwvr_*_host.exe`, eight spray and burn pictures). Settings: all of ours are still known by name `[measured, strings]`; new is **VATS** (Off / FPS / FPS XRAY / TPS / TPS XRAY, `[inferred-static]`), added to our settings file at his default `TPS XRAY`;
  his `VR Scenes` is no longer in his settings file (ours keeps the line, older versions read it). No game address that our four add-ons use is newly used by it `[measured, addresses in the file only]`. Back to the old one: tick `TTWVR 2026-12-21`, untick
  `TTWVR 2027-01-02`. Copies: `modlist.txt.bak-2027-01-02` in both profiles, our settings file before it in the kit (`2027-01-02`).
- 2026-12-29 evening: **NV Combat 0.1.0 and NV Workshop 0.1.0 (momusdigital) put in, both profiles, five lines, ALL SWITCHED OFF, never started** (FO-118, FO-119; Tefa: *"please install it but don't
  test it yet"*). Their animations and building pieces were built here from Tefa's own Fallout 4; section 6c, rows 5c-1 to 5c-5, note `modding-notes/2026-12-29-nv-combat-and-nv-workshop-in-the-list.md`.
- 2026-12-28 night: **TTWVR 1.3.1 Hotfix 2 put in as its own mod `TTWVR 2026-12-23`, both profiles, SWITCHED OFF, never started** (FO-117); 1.3h4 (`TTWVR 2026-12-21`) stays on. From KUPOkinz's own
  Discord post, `TTWVR (2).zip`, 351,900,168 bytes, sha256 7cfa2a71638eebee. **Windows flags the zip (`Trojan:Win32/Suschil!rfn`)**, and inside it one file, `NVSE/Plugins/TTWVR/shaders/FalloutNV.exe`
  (`Trojan:Win32/Wacatac.B!ml`, a verdict by machine learning; the file is new and unsigned) `[measured]`; many on his Discord got the same since 23 December `[reported]`. **That one file is LEFT OUT**; the other 803 pass the scan and no exception was
  made in Windows. The mod's own program names the case: "[shaders] ... is missing: the game compiles TTWVR's copies of its shaders itself" `[inferred-static]`, so expect the old way of preparing shaders
  (hitches or a longer start), nothing else. Changed against 1.3h4: `TTWVR.dll` (built 2026-12-23) and the three `ttwvr_*_host.exe`; new: `ttwvr_vkbatch.so` (for the Steam Frame); its settings file and `TTWVR.dat` are the same,
  and it still knows all 19 settings of `Bridge - TTWVR settings` that 1.3h4 knows. To use it: tick it and untick `TTWVR 2026-12-21`.
- 2026-12-28 evening: mountains and a fuller skyline on the Mojave horizon (FO-116): three mods, a tiny plugin of ours and the Mojave's far view made again, both profiles; section 6b. Not started yet.
- 2026-12-22 afternoon: OUR OWN mod `It Never Gets Old - EVP link` put into `mods\` (one file, `NVSE\Plugins\ngo_evp.dll`, built by `evp\build.bat`): Enhanced VR Presence's game part (FO-022). **In NO profile yet, unticked, never started.** It writes into Documents / My Games / FalloutNV / EVP (made at its first start).
- 2026-12-22 afternoon: OUR OWN mod `It Never Gets Old - Core Rules` put into `mods\` (plugin `It Never Gets Old - Core Rules.esp` + add-on `NVSE\Plugins\ngo_core_rules.dll`): **in NO profile yet, unticked, never started.** It waits for one desk start (`docs/core-rules.md` section 11). Made by `python tools/core_rules/build_plugin.py` and `core-rules\build.bat`; checked by `check_plugin.py` and `check_addon_sites.py`. When it is ticked: the plugin goes LAST in the load order (after `Titans of The New West.esp`), then the install guide check.
- 2026-12-22: Tefa's four downloads in, both profiles (`TTW VR`, `TTW VR - MCP`), nothing started yet: TTWVR 1.3h4 as mod `TTWVR 2026-12-21` (the December one unticked), NV Destruction 1.0.0, Titans of The New West 2.1.51d + its INI, and two settings mods of ours that switch their screen shakes and screen blood off for VR (rows 5a to 6). Profile files backed up beside themselves as `.bak-2026-12-22`. Install guide gone over: Wabbajack fetches the two Nexus mods by itself; nothing new for a person to do by hand. Also started: the core rules (`docs/core-rules.md`).

- 2026-12-08: fnv-mcp switched to full control (Tefa: "you can make changes!"); still only in profile `TTW VR - MCP`.

- 2026-12-08 ~12:xx: live connector fnv-mcp set up (section 1b): own profile `TTW VR - MCP` with the engine
  companion; the list (`TTW VR`) unchanged; install guide gone over, nothing to change.

- 2026-12-08 ~11:30: `INSTALL.md` written (the guide for anyone; NMC in it as an optional build of your own, Tefa's
  choice). From now on it is gone over after every change to the list (`tools/install_guide_check.py`).

- 2026-12-08 ~10:40: far view GENERATED (section 6b): `TTW VR LOD - Terrain` (3.0 GB) and `TTW VR LOD - Objects`
  (3.3 GB) at the top of the order, High Priority Core back on. Our 7 own mods marked for Wabbajack. Not seen in the
  game yet.

- 2026-12-08 ~02:00: first headset look at everything so far: Tefa, *"it looks and plays amazing"* `[reported, n=1]`.
  From here: one mod or feature at a time, each tried and written down before the next (Tefa).

- 2026-12-08 01:xx: the desktop shortcut "TTW VR - Mod Organizer" wears our own icon: I N G O in yellow, orange, red,
  blue (Tefa), Racing Sans One, made by `tools/icon/make_ingo_icon.py`; copy at `C:/Modlists/TTW VR/ingo.ico`.

- 2026-12-08 01:xx: PROJECT BACK IN WORK (Tefa unpaused it). Three more LOD resources from Begin Again's list added
  (Cliffs of Mojave, Red Rocket LOD, Wasted Return of LOD TTW).

- 2026-12-08 01:xx: CORRECTION: `bAllow30Shaders` back to 0 (it changed nothing: the game picks package 13 on this card
  either way). New mod `Bridge - TTWVR settings` above TTWVR: a copy of TTWVR.ini, so the in-game VR Settings write
  into OUR file and TTWVR stays exactly as downloaded (checked: all 802 of its files identical to the zip).

- 2026-12-08 01:xx: the 22 LOD resource mods installed and ordered (section 6b), xLODGen 132 set up, the guide's
  generation settings written down; High Priority Core unticked for the generation run. Begin Again 6.1.0's list file
  being fetched into the kit to compare.

- 2026-12-08 01:xx: far view (LOD) planned, section 6b: TTWVR read (settings only, no LOD files), recipe = VNV LOD guide
  + its TTW changes, minus the original-tree packs. Downloads asked of Tefa.
- 2026-12-08 00:4x: NMC Texture Pack (archives dated 00:33) for TTW built by Tefa with TTW's installer (section 3b), ticked, placed above
  YUP TTW. On file clashes the flora mods win (Forested Edition is loose files; Vurt's WFO archive loads after TTW's
  name). The work folder `C:\Modlists\_nmc-work` (unpacked packs, about 10 GB) can go once the game is tested.
  Not started in the game yet.
- 2026-12-08 00:3x: Nut Water Overhaul 1.0.2 added (Scriptrunner choice). NMC for TTW prepared (packs unpacked and
  checked against the recipe; `TTW NMC.mpi` in the installer folder); the installer run is Tefa's. Not started in the
  game yet.

- 2026-12-07 night: Shader Loader 1.4 and Vanilla Plus Tonemapper 1.1.2 added; our Bridge - smooth sky and Bridge -
  water fades into the far look rebuilt for this setup; `bAllow30Shaders=1`. Not started in the game yet.
- 2026-12-07 night: TTW DC Flora Overhaul - Forested Edition (Nexus file 1.7) and Wasteland Flora Overhaul 3.85 added.
  Not started in the game yet.
- 2026-12-07 evening: the fresh setup (sections 1 and 2, rows 1, 6-28, 31, 32) by Best of Times + TTWVR December
  release; profile INIs per section 4 (first three rows).
- 2026-12-22 evening: `It Never Gets Old - Core Rules` add-on rebuilt and put into `mods\` again after its desk start (own points read from the base value; rule 12 no longer refuses a rewritten form lookup). The add-on it replaced is kept in `build/core-rules-2026-12-22-evening-third/`. Test profile only; the plugin is unchanged.
- 2026-12-23 (late morning, no game started): `It Never Gets Old - Core Rules` add-on rebuilt twice and put into `mods\` (f17e372d2b737396): the creatures' own pool is out of the armor rule; the new rules 14 and 15 (armor conditions, creatures and robots) are in it, switched off. The builds it replaced are kept in `core-rules/out/`. Ticked in `TTW VR - MCP` only, as before. Four of our mods got their packing mark (`meta.ini` comments only: Core Rules, EVP link, the Titans and NV Destruction settings).
- 2026-12-23 (midday, no game started): `It Never Gets Old - Core Rules`: add-on (7e9118ac1d826...) and plugin (7adb816bf1f1...) both new in `mods\`: rules 14 and 15 switched ON with Tefa's numbers, plasma grenades and mines count as energy weapons against robots, 32 skill books for every skill (16 records more in the plugin). The files they replaced are kept in `core-rules/out/`. Ticked in `TTW VR - MCP` only, as before.
- 2026-12-23 (early afternoon, no game started): `It Never Gets Old - Core Rules`: add-on (5ef1d1969b260...) new in `mods\`: rule 16, a level-up at which no perk can be taken can be left. The one it replaced is kept in `core-rules/out/`. The plugin is unchanged. Ticked in `TTW VR - MCP` only, as before.
- 2026-12-23 (afternoon, no game started): `It Never Gets Old - Core Rules`: plugin (fcd50e056879...) new in `mods\`: eight traits changed, Logan's Loophole and Tag! off the list, the glasses without Four Eyes' Perception, the menu of the four bonus packs no longer starts, Educated's new text (23 records more). The one it replaced is kept in `core-rules/out/`. The add-on is unchanged. Ticked in `TTW VR - MCP` only, as before.
- 2026-12-23 (afternoon, no game started): `It Never Gets Old - Core Rules`: add-on (fb86d4ad2c98...) new in `mods\`: Educated gives 1 extra skill point per level-up until 23 are given, a perk pick with nothing to take waits for the next level-up. The one it replaced (5ef1d1969b26) is kept in `core-rules/out/`. Ticked in the test profile only.
- 2026-12-23 (afternoon, no game started): `It Never Gets Old - Core Rules`: add-on (204b0ed93cc8...) new in `mods\`: the starter kit, once, on leaving Vault 101. The one it replaced (fb86d4ad2c98) is kept in `core-rules/out/`. Ticked in the test profile only.
- 2026-12-23 (afternoon, no game started): `It Never Gets Old - Core Rules`: add-on (f701ca5f3558...) and plugin (8456f8d6d85c...) new in `mods\`: chems, drinks, perks and rewards that protect make every hit smaller, before the armor; Datura Hide 3 points for 2 minutes. The two they replaced (204b0ed93cc8, fcd50e056879) are kept in `core-rules/out/`. Ticked in the test profile only.
