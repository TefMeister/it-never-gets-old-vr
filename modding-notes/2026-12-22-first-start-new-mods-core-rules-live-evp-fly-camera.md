# 2026-12-22: first start with the four new mods, the core-rules live checks, EVP's fly camera question

Build PC, Fable, /lm, Tefa away (his word: start the game once the Village and Silent Hill 2 sessions were finished).
Profile `TTW VR - MCP` on the OpenXR Simulator (Mod Organizer started with `XR_RUNTIME_JSON` = the simulator's 32-bit
file for that one start, VR Bench on), the save continued by itself into the Capital Wasteland. One run, about 5
minutes, closed with the game's own quit (`qqq` through the connector). Nothing was saved in the game.

## The four mods (FO-033)

- The game starts, loads the save and plays with TTWVR 1.3h4, NV Destruction 1.0.0 and Titans of The New West
  2.1.51d all in; the crash log held only its header. `[verified-live 2026-12-22, simulator, n=1]`
- `NVDestruction.log`: "NV Destruction 1.0.0 ... data: 81 of 81 ammo, 70 of 70 energy weapons, 33 of 33 explosions found
  in the game", every hook "on". So it finds TTW's records. Nothing was shot at yet. `[verified-live, n=1]`
- Titans: its plugin is at load-order place 1B; its effect "Powered Hydraulics" sits (inactive) on the player without
  power armor. No power armor was worn; the body in the eye picture looks as before. `[verified-live, n=1]`
- The eye picture (the simulator's own capture) shows the world, both hands and the road as before.
- ⚠️ TTWVR's log, new or not known: `ERROR [move] Actor::Move at 00895110 is not the code read out of the exe: the stick
  stays the game's own walk/run`. Something else changed that spot before TTWVR looked: his own stick movement is off
  and the game's walk is used. Who: not found yet (candidates: NV Destruction, the fnv-mcp engine companion of the test
  profile, Titans' scripts cannot). To find: one start each with one of them unticked. `[verified-live that the line is
  there, n=1; the cause is a hypothesis]`
- Also in the log: `ERROR [dlss] the helper did not finish its frames before the pictures were re-made - DLSS is off
  for this session`. On the simulator only so far; to watch on the real headset.

## Core rules, read live

- `GetGameSetting iMaxCharacterLevel` = **60** in this list (TTW's record wins). Our plugin sets 50.
  `[verified-live, n=1]`
- **SPECIAL at 0:** `player.setav strength 0` is taken: `getav` answers 0.00 and the base value reads 0. But the
  value the game works with ("permanent") stays 1, and carry weight stayed 160 = 150 + 10 x 1. So the game counts a 0
  as a 1: a stat can SHOW 0 but does what 1 does. Starting "from 0" is possible only as a number on the screen; the
  first point (0 to 1) would then change nothing. `[verified-live, n=1; the Pip-Boy screen itself not looked at]`
  Put back to 1 after.
- The test save's character already has Strength, Perception and Endurance at 1 (an old test), so nothing about the
  start values was learned from it.

## Enhanced VR Presence on Fallout (FO-022): the fly camera question, answered

- Moving the simulator's head 1 m sideways and 1 m forward moved the PLAYER about 56 units: TTWVR walks the body with
  the head, as the 2026-12-08 note feared. `[verified-live, n=1]`
- With the game's own free camera (`tfc`) on, the body stays put when the head moves (x unchanged to the hundredth),
  BUT the picture in the eye stops following the head and stops updating altogether (still showed night after the
  clock was set to noon) until `tfc` is switched off. So `tfc` alone is not the fly camera. `[verified-live, n=1]`
- So EVP on Fallout needs a small game part of ours (an xNVSE add-on, as for every game so far), which at least:
  holds the player where he stands while the app flies (undoing the walk TTWVR adds from the head), writes the
  heartbeat file (`evp_state.json`: weapon in hand, the tabs it answers), in a real folder both sides see
  (`Documents/My Games/FalloutNV/EVP`: Mod Organizer's pretend Data folder is invisible to the app). On the app's side:
  Fallout as a fourth game (`FalloutNV.exe`), that folder, the fly camera and Freeze tabs first. The hand on a slider
  goes through the simulator's controller (VR Bench), the zones through our own copy of TTWVR's data pack.
  That is the next job: design first (`MODEL: FABLE`), then build with no game running, then one desk start.
