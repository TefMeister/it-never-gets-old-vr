# Floating papers outside Vault 101, measured (FO-023) and the desk test on the simulator again

2026-12-08 evening, Build PC, Opus. Tefa at the monitor, playing through the OpenXR Simulator with the Xbox pad
(Lanes 0.132.0 `vrbench.py pad`), profile `TTW VR - MCP`, a copy of Save 5 (just outside Vault 101).

## What Tefa saw

*"the papers in view right now, they float off the ground like 5-10 cm or so"* (earlier: "stuff on the ground being
raised up from the ground ... right after getting out of the vault in fo3").

## What it is `[measured]`, n=1 sheet

- The papers are ONE flat static, `StreetLitter01` (FalloutNV.esm 0001F4B4, model
  `Architecture\Urban\Decals\StreetLitter01.NIF`, OBND -275,-226,0 .. 275,220,0: a flat plane), placed ref
  06022E47 (Fallout3.esm, overridden by TaleOfTwoWastelands.esm), scale 0.85, so about 8 x 6 m.
- Placement: FO3 z 13376.79, rot 3.0 / 353.0 / 85.94 deg; TTW z 13374.04, rot 3.4 / 355.0 / 85.94 (TTW already
  lowered and re-tilted it once).
- The ground under it (fnv_raycast ground_at, the road object, the sheet itself has no collision) at the middle and at
  eight points 170 units out: 13373.07 middle; ring 13348.3 .. 13390.8, so the road bends and rises ~43 units (~60 cm)
  across the sheet.
- The sheet's surface at those points, with the rotation convention that fits (world = Rx(-x) Ry(-y) Rz(-z) of the
  local plane; the other three conventions give +-25 unit gaps both ways, this one gives all-positive small gaps):
  above the road by 10.8, 4.3, 1.8, 1.8, 1.5, 0.9, 1.3, 9.5 units, 1 unit at the middle. **About 1.3 to 15 cm, ~6 cm
  on average**: Tefa's 5-10 cm.
- Cause: a flat sheet over a curved road cannot touch everywhere. Vanilla FO3 has it too (higher still). In VR the
  depth shows it; on a flat screen it does not. **Not the far view (FO-021), nothing of ours.**

## The fix chosen (Tefa: "4 ... yes please"), logged for later ("just log it as something that needs doing")

A plugin of ours that, for every flat litter/paper sheet in both worldspaces, re-tilts it to the best-fit plane of
the ground under it and lowers it until the lowest sampled point touches. Ground heights exist only in loaded cells,
so the measuring is done in the running game, cell by cell. First steps: count the refs (fnv_record users of each
flat STAT), see whether the connector can batch the rays, then a small pilot on the cells outside Vault 101.

## The desk test on the simulator, how it runs now `[verified-live 2026-12-08, n=1]`

- Start: Mod Organizer, profile `TTW VR - MCP`, shortcut "Tale of Two Wastelands", with `XR_RUNTIME_JSON` set to the
  simulator's 32-bit runtime file for that one start (the PC's own runtime is not touched).
- Our test-only mod `Bridge desk test - continue on start` (MO2 mods folder, top of that profile only):
  `NVSE/Plugins/Tweaks/INIs/zzBridgeDeskContinue.ini` (from `desk-flat-mod/`: continue the newest save, no pause when
  the window is not in front) and `NVSE/Plugins/bridge_desk.dll` (from `desk-shim/out/`: hides Virtual Desktop's
  empty body memory; **without it the world is pure black while the VD Streamer runs**, as on 2026-11-11).
- That profile's `falloutprefs.ini` has `bUse Joystick=0` (backup `.bak-2026-12-08-padoff`), so the pad reaches the
  game only through VR Bench. Its `falloutcustom.ini` save path is `Saves\TTW VR MCP\` (backup
  `.bak-2026-12-08-savepath`), so Tefa's playthrough saves are never touched.
- `vrbench.py start <FalloutNV.exe>` then `vrbench.py pad start`: proven with a pretend pad: 2 s of stick forward walked
  ~675 units straight ahead, 1 s of right stick turned ~121 deg.
- Not working yet: drawing the weapon (the console's SetAlert and the "ready" key do nothing; the VR mod wants a
  holster grab with the hand).
