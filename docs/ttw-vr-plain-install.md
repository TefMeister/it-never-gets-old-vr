# TTW VR, plain: how to install it again from nothing

Written 2026-12-07 after Tefa set it up on the Build PC and said: *"all works as it should. please save these install
instructions if we ever need to reinstall it all"*. This is the plain setup: Tale of Two Wastelands + KUPOkinz's TTWVR
(Tale of Two Realities) + the small engine fixes they need, in one Mod Organizer. It replaced our big modlist
(It Never Gets Old VR), which was uninstalled on 2026-12-06.

**The install kit:** every file below is kept in `D:\TTW VR install kit` on the Build PC (copied 2026-12-07), so
nothing has to be found on the web again unless a newer version is wanted. KUPOkinz's own guide is in it as
`stepbystepTTRinstallguide.txt` (his weapon guide as `TTWVR Setting Up Custom Weapons.md`); the steps here follow it.

**What is in the setup NOW, with every version, link, kit file and build command: `docs/ttw-vr-mod-trail.md`.**

## 2026-12-07 evening: the reinstall with the newer TTWVR (this is now the current setup)

Done from nothing after the morning's clean-up, following KUPOkinz's Discord install guide: Best of Times
(thebestoftimes.moddinglinked.com) exactly, up to its Performance Guide link, then TTWVR. Differences from the list below:
- Mods are exactly Best of Times' Essentials list (no OneTweak, Controller Support, SUP or AnhNVSE this time); YUP TTW
  13.9.1 from mod.pub; TTW 3.4 is still the current installer (YUP's file names 3.4.0).
- xNVSE 6.4.9 copied straight into the New Vegas folder and the 4GB Patcher run there (Best of Times' way; Root Builder
  is in Mod Organizer's plugins but unused). The original exe is kept beside it as `FalloutNV_backup.exe`.
- TTWVR is KUPOkinz's December release (`TTWVR.zip`, files dated 2026-12-01).
- Profile `TTW VR`: Best of Times' FalloutCustom.ini block, saves in `Saves\TTW VR\`, music and main menu music 0.
- Desktop: "TTW VR - Mod Organizer" (start the game here) and "Fallout VR - Lanes" (a still Claude window for questions
  in the headset; it reads `docs/ttwvr-controls.md`).
- The unpack + mod order was done by a script (Mod Organizer's order, top wins): picture, TTWVR, Stewie grabbed weight
  off, Console Paste, Improved Console, Crash Logger, Mod Limit Fix, UIO, kNVSE, ActorCause, VATS Lag Fix, Fast Weapon
  Lag Fix, Engine Optimizations, Stewie INI, Stewie, NVTF INI, NVTF, ShowOff INI, ShowOff, JohnnyGuitar preset,
  JohnnyGuitar, JIP INI, JIP, TTW NVSE, [Utilities], YUP TTW, Tale of Two Wastelands.
- Added later the same evening (Tefa's downloads, copies in the kit): TTW DC Flora Overhaul - Forested Edition 3.3.1
  (Nexus 71839, `Flora Overhaul.esp`) above Vurt's Wasteland Flora Overhaul 3.85 (Nexus 39856, `Vurt's WFO.esm`; its
  optional `WFO-OtherModsCloseLODFix.esp` left off), both just above YUP TTW; plugins last in the load order. Profile
  files backed up as `*.bak-2026-12-07-flora`. Not started yet `[inferred-static]`.
- Sky rings and water line fixes rebuilt for this setup (same night): Shader Loader - NVSE 1.4 (Nexus 87814) and
  Vanilla Plus Tonemapper 1.1.2 (Nexus 91500) from Tefa's downloads, plus our own `Bridge - smooth sky`
  (`tools/dither_pso.py` at 2.5 on the tonemapper's three ISHDRBLENDINSHADER*.pso) and `Bridge - water fades into the
  far look` (`tools/water_blend.py` on the game's `shaderpackage019.sdp`: 30 near-water shaders, plus
  `tools/water_seam.py`'s WATER000.vso grown 64). Order, top wins: menu picture, smooth sky, water fade, tonemapper,
  Shader Loader, TTWVR ... **Needed for it: `bAllow30Shaders=1`** in the profile's fallout.ini and falloutprefs.ini
  (was 0, so the game ran the old shader package 13, ps_2_x, which the tools cannot change and which would not
  match the tonemapper's ps_3_0 files; backups `*.bak-2026-12-07-sm3`). Not started yet `[inferred-static]`;
  RendererInfo.txt should say Shader Package 19 after the next launch.
- The "Fallout VR - Lanes" window has its own terminal profile (same name; Tefa 2026-12-07): the green monitor look,
  but Tefa's messages yellow, added lines green, removed lines red, purple and white as real colours (scheme
  `RobCo Fallout VR`, shader copy `fallout-vr-lanes-still.hlsl` in Windows Terminal's LocalState folder; settings backed
  up as `settings.json.bak-2026-12-07-fallout-window`). Other Claude windows are unchanged.

## What it is made of

| Part | Where it comes from | Kit file |
| --- | --- | --- |
| Fallout 3 GOTY + Fallout: New Vegas | Steam, fresh installs | (Steam) |
| Tale of Two Wastelands 3.4 | ttw.gg, built by its installer from both games | `Tale of Two Wastelands 3.4-...7z` |
| xNVSE, JIP LN + its INI, JohnnyGuitar, ShowOff + its INI, kNVSE, SUP, AnhNVSE, UIO, ROOGNVSE (TTW's own), Console Paste, Improved Console, Crash Logger, Mod Limit Fix, FNV 4GB, OneTweak, Controller Support, VATS Lag Fix, Combat Lag Fix, ActorCause Save Bloat Fix, YUP TTW | Nexus (the Best of Times TTW guide's basics) | not in the kit: copied from the old list on 2026-12-06; re-download from Nexus if needed |
| lStewieAl's Tweaks and Engine Fixes 10.05 | Nexus 66347 | `Stewie Tweaks 66347 10.05 ...zip` |
| **Stewie Tweaks INI** (a SEPARATE download on the same page) | Nexus 66347, Main files | `Stewie Tweaks INI-66347-2-1-...zip` |
| lStewieAl's Engine Optimizations | Nexus 80993 | not in the kit |
| NVTF - New Vegas Tick Fix 10.61 | Nexus 66537 | `NVTF-66537-10-61-...7z` |
| **NVTF INI** (a SEPARATE download on the same page) | Nexus 66537, Main files | `NVTF - INI-66537-1-06-...7z` |
| TTWVR 1.2 (KUPOkinz) | the pinned comment of his thread | `TTWVR 1.2.zip` |
| Our small fix: Bridge - Stewie grabbed weight off | this repo, `bridge-mods/` | (repo) |
| Tefa's main menu picture | `tools/menu_picture.py` makes it | `never get sol.png` |
| The Mod Organizer look (Tefa's poster theme) | made by `tools/mo2_style_ingo.py` | `D:\Mod Organizer themes\It Never Gets Old VR` (with a HOW TO USE note) |

## Steps

1. **Fresh games.** Install Fallout 3 GOTY and Fallout: New Vegas through Steam (verify both if they are already there).
   KUPOkinz's guide asks for empty `Documents\My Games\FalloutNV` and `...\Fallout3` folders; back up the saves first.
2. **Mod Organizer 2**, portable, in `C:\Modlists\TTW VR`, game = TTW, game path = the New Vegas folder.
   Plugin needed: **Root Builder** (the xNVSE and 4GB files go into the game folder only while the game runs).
3. **TTW:** run the TTW installer from the kit; install its output as a mod (`[NoDelete] TTW 3.4`).
4. **The basics** from the table, each as its own mod. Two of them need their SEPARATE INI download, or the game
   shows a box at start and that plugin switches itself off (and Stewie's leaves a hook behind that crashes the game):
   - Stewie's Tweaks: put `nvse_stewie_tweaks.ini` in the mod's `NVSE\plugins\`. The INI is a two-line starter;
     Stewie fills in all ~4,500 lines at the first start.
   - NVTF: put `NVTF.ini` in the mod's `NVSE\Plugins\`. Its `bFastExit = 1` is what stops the game hanging on Quit.
5. **TTWVR 1.2:** install `TTWVR 1.2.zip` as a mod (it is laid out as a mod already), near the top of the list.
6. **Our fix** `Bridge - Stewie grabbed weight off` (one INI line; Stewie's grabbed-weight hook crashed rung 5 on
   2026-11-14, see `modding-notes/2026-11-14-the-rung-5-crash-is-stewie-s-grabbed-weight-hook.md`).
7. **The picture:** `python tools/menu_picture.py "never get sol.png" "<mod>\textures\interface\main\main_background.dds"`
   into a mod of its own ("TTW VR main menu picture"), ticked, at the top (it must win over TTW's own picture in
   `TaleOfTwoWastelands - Textures.bsa`). Nothing else changes for it.
8. **The look:** copy the theme's stylesheets into Mod Organizer's `stylesheets\`, Settings > General > Style
   "It Never Gets Old VR"; `Splash.png` next to `ModOrganizer.exe`.
9. **Profile `TTW VR`:** game INIs with `SLocalSavePath=Saves\TTW VR\` (fallout.ini and falloutprefs.ini), so its saves
   stay apart; in-game music off (`fDefaultMusicVolume=0`).
10. **In VR:** stand straight and open Virtual Desktop (sets the height), Run from Mod Organizer, then in the game do
    KUPOkinz's "mummy pose" (arms straight out) and hold both triggers until it buzzes (height calibration).

The order in the 2026-12-06 profile (top wins): picture, TTWVR 1.2, Stewie grabbed weight off, Improved Console,
ActorCause, Combat Lag Fix, VATS Lag Fix, YUP TTW, Crash Logger, Controller Support, OneTweak, Engine Optimizations,
Stewie's Tweaks, UIO, ShowOff INI, ShowOff, ROOGNVSE, NVTF, kNVSE, JohnnyGuitar, Mod Limit Fix, JIP INI, JIP, SUP,
Console Paste, AnhNVSE, FNV4GB, NVSE, TTW 3.4.

## Its own VR settings

In the game: Settings > **VR Settings** (resolution, upscaler and its level, frame generation, ray tracing, sharpness,
turning, UI, spectator view; Y = defaults). They are saved in `TTWVR 1.2\NVSE\Plugins\TTWVR\TTWVR.ini` inside the mod.

## Seen working

2026-12-06/07, Quest 3 over Virtual Desktop, RTX 5080: starts in VR at 90 Hz, the VR Settings page works, and with
NVTF's INI in, it quits cleanly. Tefa: *"all works as it should"* `[reported, n=1]`.
