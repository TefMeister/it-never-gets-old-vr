# FO-037: who changes the game's code at Actor::Move (0x00895110) before TTWVR looks: kNVSE

From: the background reader of the 2026-12-22 live session. For: the modding lane (FO-037).
Method: files only, no game running, nothing attached. Scripts (read-only) are in the session scratch folder
`reader/` (`scan_dlls.py`, `pedis.py`); they are small and can be copied into `tools/` if wanted.

## The answer in one line

**kNVSE (`kNVSE.dll`, version 47, file dated 2026-12-06) writes a jump over the first 5 bytes of Actor::Move.**
NV Destruction and the fnv-mcp engine companion do not carry that address at all.

## What was measured (the bytes are in the files)

Every DLL in every mod ticked in the profile "TTW VR - MCP" (31 DLLs in 24 mods) plus `nvse_1_4.dll` and
`nvse_steam_loader.dll` from the game folder was searched for any 4-byte little-endian value from 0x00895110 to
0x00895140. `[measured]`

| DLL | Hits | What the code around them is |
| --- | --- | --- |
| `kNVSE.dll` | 8 | **a write**: see below |
| `TTWVR.dll` (2026-12-21, 1.3h4) | 4 | his own check and his two error lines (the "is not the code read out of the exe" text) |
| every other one, including `NVDestruction.dll`, `fnvmcp_engine.dll`, `ngo_core_rules.dll`, `ngo_evp.dll`, `bridge_desk.dll`, Stewie's Tweaks, JIP LN, JohnnyGuitar, ShowOff, NVTF, Engine Optimizations, xNVSE itself | 0 | nothing |

kNVSE, at its own address 0x1006C45E to 0x1006C4AA (inside a routine that starts at 0x1006C300) `[measured]`:

```
push 0x895110 ... call edi            ; make the spot writable (edi = an imported function, called with 4 arguments:
                                      ;   address, 4, 0x40, &old = the shape of VirtualProtect)
mov byte ptr [0x895110], 0xE9         ; first byte becomes "jump"
mov eax, 0x1006BF70 ; sub eax, 0x895115 ; mov [0x895111], eax   ; the jump goes to kNVSE's own function 0x1006BF70
```

Beside it, at 0x1006BF60, kNVSE keeps a copy of the game's first three instructions and a jump back:
`push ebp; mov ebp, esp; sub esp, 0x18C; mov eax, 0x895119; jmp eax`. That is the game's own start of Actor::Move
(`55 8B EC 81 EC 8C 01 00 00`, read from the unpacked program at 0x00895110) followed by a jump to the 10th byte.
`[measured]`

TTWVR's check, at its own 0x102C6E50 `[measured]`: it asks whether 9 bytes at 0x00895110 can be read, then compares
them with a 9-byte copy it carries (`55 8B EC 81 EC 8C 01 00 00`, at its 0x10845980); any difference prints
`[move] Actor::Move at %08X is not the code read out of the exe: the stick stays the game's own walk/run` and it
does not hook. The older TTWVR in the list (mod `TTWVR`, the December one) carries the same address 4 times as well.

The same kNVSE routine makes four more writes in a row, each a 5-byte call: 0x00493DC0, 0x00571982, 0x00913B88,
0x00913C87. The routine has no branch in it: nothing in it reads a setting. `[measured]`

## What is inferred (not seen running)

- **That kNVSE is the one TTWVR trips over.** It is the only ticked DLL that carries a write to that address as
  plain numbers, and its write changes exactly the bytes TTWVR compares (bytes 1 to 5 of the 9). `[inferred-static]`
  Not excluded: a DLL that builds the address at run time (from a table, or by adding to a base) would not show in
  a search for the plain number. None of the usual suspects does that as far as the search can tell.
- **Order.** kNVSE's write has to be in place before TTWVR checks. xNVSE loads plugins by file name and "kNVSE"
  comes before "TTWVR"; when exactly kNVSE runs its patch routine (at load, or at a later xNVSE message) was not
  traced. `[hypothesis]` for the timing; the log line itself says the bytes had already changed.
- **It cannot be switched off in kNVSE's INI.** The patch routine is one straight line and its caller (around
  kNVSE's 0x1007157A) is a straight run of patches too, at least in the part read. `[inferred-static]`
- **What kNVSE does there:** its function 0x1006BF70 first runs the game's own Actor::Move (through the copy above),
  then, for an actor that is alive, not deleted, with its 3D loaded and animation data present, calls one of its
  own routines (0x1006BAA0) on that actor's animation data, and for the player a second time on the first-person
  animation data (player + 0x690). So it is "after every move, do something with the animations", most likely its
  movement start/stop transitions or root-motion fixes. `[inferred-static]`
- **The line is probably not new today.** kNVSE 47 is ticked in both profiles (`TTW VR` and `TTW VR - MCP`), and both
  TTWVR versions carry the check. `[inferred-static]`; an older TTWVR log would settle it.
- ⚠️ **Loading TTWVR before kNVSE would not help, it would hide the problem.** kNVSE does not read what is at the
  spot: it writes its jump blind and its copy of the game's start is fixed in its file. If TTWVR had hooked first,
  kNVSE's write would silently take TTWVR's hook away again (TTWVR would log success and the stick would still be
  the game's walk). `[inferred-static]`

## What would prove it, and the ways out

1. Proof, one start: untick kNVSE (and Titans of The New West, which needs it) and look for the `[move]` line in
   TTWVR's log. Gone = confirmed.
2. Ways out, none built: (a) tell KUPOkinz: his check could accept "E9 + kNVSE" or hook one step further in (at
   0x00895119, where kNVSE jumps back to, the game's code is untouched); (b) live without TTWVR's own stick movement
   while kNVSE is in (the game's walk is used, as the log says); (c) drop kNVSE, which also drops Titans' animations.
   A helper of ours that re-does TTWVR's hook is not suggested: it would be riskier than what it guards.

## Files

- kNVSE: `C:/Modlists/TTW VR/mods/kNVSE/NVSE/Plugins/kNVSE.dll` (a `kNVSE.pdb` lies beside it: the names of the
  routines above could be read from it if ever needed; not done, it is 21 MB).
- TTWVR: `C:/Modlists/TTW VR/mods/TTWVR 2026-12-21/NVSE/Plugins/TTWVR.dll`.
- Game: Actor::Move starts at 0x00895110 in the unpacked program; nothing in the game's code refers to it by a plain
  address (it is reached by relative calls or through an object's function table).
