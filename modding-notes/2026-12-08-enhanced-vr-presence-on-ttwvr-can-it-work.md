# 2026-12-08: Enhanced VR Presence on TTW VR: can it work? (static look, no game run)

Tefa, 2026-12-08: *"can you please see if you can now get enhanced vr presence to work with fallout?"* (EVP = our own
desktop app, `enhanced-vr-presence`, built on Village as RE8-107, basics ported to The Darkness as DRK-026.)

## What EVP needs from a game (from its README and Village's design)

1. A fly camera: the OpenXR Simulator's head moved by EVP's command file, while the body stays still.
2. A hand placed by EVP instead of by the controller ("puppet"), moved along a move on a slider (key frames).
3. Data files the game reads: grip zones, hand poses, move key frames, holsters.

In Village and The Darkness our own mod code is the game half. In TTW VR the hands belong to KUPOkinz's TTWVR, which
stays exactly as downloaded (Tefa 2026-12-08).

## What TTWVR is (read from its December release, all `[inferred-static]`)

- **OpenXR, not OpenVR**: its log (`My Games\FalloutNV\TTWVR.log`) says "OpenXR: runtime 'VirtualDesktopXR'". It also
  ships `openvr_api.dll`. The OpenXR Simulator ran this game on 2026-11-19 (TTWVR 1.0), so the fly camera's head and
  the robot's hands (VR Bench) have a way in.
- **All its hand data is in one pack, `NVSE\Plugins\TTWVR\TTWVR.dat`** ("TVPK", 19 files, plain text except two
  `.bin`): `grips-pose.txt` (per-weapon hand and finger poses, from the game's .kf), `twohand-grip.txt`,
  `pistol-zones.txt` (slide / grip / mag boxes per weapon, in the Weapon node's frame: the same idea as our grip zones),
  `mag-poses.txt`, `mag-grip.bin`, `reload-anim.txt` (weapon-part key frames of each reload), `handling.txt`
  (magazine wells, reaches), `scopes.txt`, `seats.txt`, `attack-anim.txt`, `throw-anim.txt`, melee files. Each file's
  header names the tool that generated it and says "regenerate rather than hand-edit". Unpacked read-only copy:
  `D:\TTW VR install kit\TTWVR December data (read-only copy)\` (`tools/ttwvr_dat.py`).
- **It reads ONLY the pack**: the routine at `TTWVR.dll+0xBEB80` opens `TTWVR.dat`, checks "TVPK" version 1, finds
  the named entry, and otherwise logs "[data] %s could not be opened / has no %s"; no loose-file fallback (capstone
  disassembly 2026-12-08). So our changes = **our own full `TTWVR.dat` in our own mod above TTWVR** (Mod Organizer's
  order wins; his file untouched). Wabbajack ships that as a patch against his downloaded file (it does that by
  itself for a changed copy of a downloaded file), so none of his file is handed out.
- **It already has in-game tuning of its own**: `My Games\FalloutNV\TTWVR.state` holds `SavedSlots`, `SavedSpots`,
  `SolvedForearm`, `SavedHeight`, `SavedMagazinePoses`, `SavedMagazineHolds` (posing a magazine in the hand: A / X
  held a second); per-save files in `TTWVR-guns`, `TTWVR-mags`. And a developer command file `NVVR-cmd.txt` (its
  vocabulary not read yet).

## So: the shape that fits

- **Fly camera:** the simulator's head, as on Village. Holding the body still is the open question (TTWVR moves the
  body with the head); candidates: pausing through fnv-mcp, or EVP moving the head and the controllers together.
- **The hand on a slider:** move the SIMULATOR'S CONTROLLER (VR Bench's robot hand) along the move, instead of a puppet
  inside the game. No game code of ours needed for that; TTWVR follows the controller as it would follow Tefa's hand.
- **Edits:** EVP reads and writes our own copy of TTWVR's text files (`pistol-zones.txt` first: its boxes are our grip
  zones), a small tool repacks them into our `TTWVR.dat` in mod `Bridge - TTWVR data`, the game restarts to read it
  (whether TTWVR reads the pack again on a save load: not known). When KUPOkinz releases a new TTWVR, the tool repacks
  our changed files onto his new pack.
- **fnv-mcp** (full control) gives the live numbers: where the hand bones and the Weapon node are each frame, to draw
  the zones in EVP's window and check a pose.

## Open before building

1. Tefa said on 2026-12-06 that EVP on other games waits until it is finished on Village (DRK-026). Does Fallout go
   ahead of that?
2. Body still while the head flies (above).
3. `NVVR-cmd.txt`'s commands: maybe a reload of the data, which would save the restart.
