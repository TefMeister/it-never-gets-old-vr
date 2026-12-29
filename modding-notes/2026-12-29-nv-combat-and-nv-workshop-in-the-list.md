# NV Combat and NV Workshop put into the list, switched off (FO-118, FO-119), 2026-12-29

Tefa, 2026-12-29: *"this is for Fallout modlist, i'm sure this is a lot of work to get it all working in TTR, but i'm also
sure it's not impossible. please install it but don't test it yet"* and *"that too"* (NV Workshop). Both by momusdigital
(NV Destruction, fnv_decomp), MIT, made with AI agents. **The game has not been started with either.**

| | NV Combat 0.1.0 (pre-beta) | NV Workshop 0.1.0 (early beta) |
| --- | --- | --- |
| What | Fallout 4's gun handling, movement, hits, enemy behaviour, deathclaws | Fallout 4's settlement building at 12 places in the Mojave |
| Published | 2026-12-29 (the day it went in) | 2026-12-27 |
| Never tried by its maker | the game on Windows, Tale of Two Wastelands | the same, and a gamepad: keyboard and mouse only |
| Built here from the person's own Fallout 4 | the animations | the building pieces and `NVWorkshop.esp` |

## Looked at before anything ran

- Lanes' download check: yellow (0 and 2 days old). Told Tefa; answer: *"Yes, both (Recommended)"*.
- Windows' scanner: nothing, all three files. Fingerprints equal to the ones on the release page.
- Both setup programs are packed Python. Unpacked without running: NV Combat's 37 scripts are byte code for byte code the
  public source `[measured]`; NV Workshop's 71 differ from the source in 21 files, every difference the maker's own
  folder names `[measured]`. No network code of their own; the registry is only read, to find the games.

## The setup programs must read OUR game data

By themselves both take Steam's plain New Vegas. In this list Tale of Two Wastelands replaces `FalloutNV.esm` (331 MB against
246) and the big archives (`Fallout - Meshes.bsa` 1,970 MB against 1,062) `[measured]`. `tools/fo4_mods/game_view.py` makes a folder of hard
links to the files the profile really loads (Steam's Data, then every ticked mod), and both programs are pointed at that.

### What Two Wastelands broke in both setups, and the way round it

Both setups 0.1.0 were made for the plain game and know only its archive names. Two Wastelands moved files out of
`Fallout - Meshes.bsa` into archives of its own, so both stopped on the first run `[measured]`:

- **Animations:** `KeyError: 1hpaimis.kf`. 34 of the 2,553 people's and deathclaw animations are not in that archive any more
  (27 of them are in `TaleOfTwoWastelands - Main.bsa`), 193 others are changed ones. `people_archive.py` writes one archive
  with every animation as OUR list plays it (2,882 files, read back the same), the "Titans of The New West" ones included.
- **Building pieces:** `boards.dds: no vanilla shape found to measure`: the wood shacks it measures moved too.
  `game_view.py mixed` gives it our list's plugins with the archives as Steam ships them.

The skeleton is no trouble: all 66 bones sit in the same place in the plain game, in Two Wastelands and in the VR mod, which
only adds six of its own `[measured]`.

### What came out (evening of 2026-12-29)

| | NV Combat Animations | NV Workshop pieces |
| --- | --- | --- |
| Files | 13,620, 2.5 GB | 4,084, 0.4 GB |
| The maker's own figure | 12,848 | 4,084 |
| Time here | 58 minutes | 36 minutes |
| Every file opens by its first bytes | yes | yes |
| Pictures the models name and nobody has | none named | 0 of 407 |
| Replaces a file of a ticked mod or an archive | 0 | 0 |

All `[measured]` with `tools/fo4_mods/check_parts.py`. The 772 animations more than the maker's: our list has 83 weapon animations that the plain
game's archive does not (the add-ons' and Fallout 3's guns), and 778 files carry their names (a rough match by name). `NVWorkshop.esp`
(80ebe494ed288add) asks only for `FalloutNV.esm`. In both profiles all five lines are off and `NVWorkshop.esp` is not in the load order.
**None of this says that it works in the game.**

## Where they meet KUPOkinz's VR mod (read, not run)

Of NV Combat's 75 patched spots, 10 are also named in `TTWVR.dll` (1.3h4 and 1.3.1 alike) `[inferred-static]`:

| Spots | NV Combat uses them for |
| --- | --- |
| 008987E4, 0087C334 | a kill: death animations |
| 0087C4DA, 0089A738, 008B91E1, 009B0503, 009C1E96, 009CBDE8 | a hit: flinches and staggers |
| 009E9F16, 009E9F2F | the player's own legs (off in our settings, but the hook is still placed) |

`NVCombat.dll` should load before `TTWVR.dll` (plugins load by name) `[inferred-static]`; then the VR mod finds those ten already changed. It checks some spots before it
changes them and leaves a part of itself off when the code is not the game's own (FO-037 is that). So the first thing to read
after the first start is BOTH logs: `NVCombat.log` (lines `OFF:` and `hooked again after us by`) and TTWVR's own (lines
`is not the code read out of the exe`). NV Combat places all its hooks whatever its settings say; a part that is off passes the
call on. `kNVSE`, Stewie's Tweaks, JohnnyGuitar and ShowOff share a few others.

NV Workshop patches 11 spots; TTWVR names six of them, mostly functions everybody calls. To watch: 00573170 (its menu), 00699000
(undo), 0089D900 (raids, the kill function).

The VR mod's `skeleton.nif` has every bone of the game's own and a few more `[measured]`, so the made animations should fit.

## Our settings for the headset

`Bridge - NV Combat settings for VR`: NV Combat's own settings file with 50 switches at 0: everything that moves the player's view,
aim, crosshair, gun, speed or body, the bash key, the quick throw, stimpaks by hand, the Pip-Boy repair. The headset and KUPOkinz's mod do
those. **What stays on is about other people:** flinches, staggers, falls, deaths, cover, flanking, grenades, melee
fighters, deathclaws, and bullets that hit at once.

## What VR still needs (FO-118, FO-119)

1. NV Combat: the first start and the two logs; then a fight with people and one with a deathclaw.
2. NV Workshop: the build menu listens to the keyboard only (E, R, Tab, Q, C, arrows, X, Z, T, G, F7). In VR those need
   controller buttons. A held piece follows the game's world camera, so it should hang where the head looks `[inferred-static]`.
3. NV Workshop asks for NV Destruction newer than 2.1.0 for boards that break one by one; the list has 1.0.0 (2.1.0 is out).
4. Our core rules (toughness, armor) against NV Combat's stagger and kill rules: not looked at yet.
5. The 12 places are all in the Mojave; none in the Capital Wasteland.
