# FO-031, second file: other add-ons in the list already sit on the hit path (JIP LN replaces the armor maths)

From: the background reader of the 2026-12-22 live session. For: the modding lane (FO-031).
Adds to and partly corrects: `inbox/2026-12-22-reader-fo-031-where-a-hit-becomes-health-and-armor-wear.md`
(written just before this one in the same reader run; its addresses stand, one of its suggestions is withdrawn, see
"What this changes").
Method: the same search as for FO-037 (`reader/scan_dlls.py` in the session scratch folder), run over the 31 DLLs
of the mods ticked in "TTW VR - MCP" for the addresses of the hit path. Files only.

## What was measured

| Spot in the game | Who carries its address | What the code there does |
| --- | --- | --- |
| **`HitData::ReduceDamage` start, 0x009B5A30** | **JIP LN (`jip_nvse.dll`)**, at its 0x10012A82 | `push 0xE9; push 0x1000FCA0; push 0x9B5A30; call <its patch helper>`: a jump written over the start of the function, to JIP's own function 0x1000FCA0. That function looks at who called it (compares the return address with 0x009B5628 and 0x009B5707) and then does its own work on the hit record. |
| **the armor-wear call, 0x0089D2FF** (inside `Actor::HitMe`) | **JIP LN**, at its 0x1001282B | `push 0x1000E4E0; push 0x89D2FF; call <its "write a jump" helper 0x100069E0>`. JIP's piece at 0x1000E4E0: wear = the smaller of (the hit record's +0x28) and (a number at +0x6C of the worn piece's base record x a constant of JIP's), then it calls the player's `DamageEquipment` 0x009508B0 itself and jumps back to 0x0089D362 (the end of the wear block). |
| `Actor::HitMe` start, 0x0089A760 | TTWVR (`TTWVR.dll`), 6 places around its 0x101A65C7 and 0x101FB1B8 | pushes and stores of the address: the shape of a hook being set up plus its log lines. Not read further. |
| `Actor::DamageHealthAndFatigue` 0x0089D6F0 | Stewie's Tweaks, at its 0x10078E35 | a call of the game's function from inside a function of Stewie's (a wrapper). Where Stewie plugs that wrapper in was not traced. |
| the suggested hook, 0x0089B26B to 0x0089B290 | nobody | (three hits in the 64-bit DLSS / FSR libraries are chance data, they cannot touch a 32-bit game's code) |
| the last step, 0x0089D81B to 0x0089D830 | nobody | |

All rows `[measured]`: the instructions are in the files.

## What is inferred

- **In this list the game's own `ReduceDamage` most likely never runs: JIP LN's version does.** A jump over the
  first bytes of a function replaces it unless the new code calls the old one back. Whether JIP's function ends by
  running the rest of the original was not read (its body is long: it leaves at 0x100105BC for two of the
  callers). `[inferred-static]`. Whether JIP installs these two only when one of its INI options is on was not
  traced either; they sit in a long straight list of patches. `[hypothesis]`
- JIP's wear piece caps the wear of one hit by a share of the piece's own full condition. `[inferred-static]`
- TTWVR hooks the start of `HitMe` (hit feedback, haptics or similar). `[hypothesis]` for the purpose.

## What this changes in the first file

1. **The suggested hook stays as it is.** The health call at 0x0089B287 is free, lies after JIP's maths and
   TTWVR's hook have had their say, and before JIP's wear piece. Step order in this list:
   JIP's `ReduceDamage` -> TTWVR's `HitMe` hook -> the game's `HitMe` up to the health call -> **OURS** -> health
   taken (through Stewie's wrapper, if it is in the path) -> JIP's wear piece.
2. **"Set the hit record's +0x28 to 0 so the game does not wear the armor a second time" still works**, and now
   it is JIP's piece that it quietens: the test `+0x28 > 0` at 0x0089D28C comes before JIP's jump at 0x0089D2FF,
   and JIP's own piece takes the smaller of its cap and +0x28. `[inferred-static]`
3. **❌ The idea "make DR and DT read as 0 at 0x009B5B33 and 0x009B5C85" is withdrawn for this list**: those
   instructions belong to the game's `ReduceDamage`, which JIP has jumped over. To switch DR and DT off here, the
   choices are: (a) data: our plugin and add-on keep the two actor values (18 and 76) at 0 for everyone, which
   JIP's maths then reads like the game's would; (b) our step undoes the reduction using the hit record's +0x18
   (the damage before armor) with the caveats of the first file; (c) read JIP's function properly first (its
   source is public: the JIP LN NVSE repository on GitHub) and decide then. (c) before anything is built.
4. The add-on's start-up check for this rule should also log whether 0x009B5A30 and 0x0089D2FF still hold the
   game's bytes (`55 8B EC 81 EC A8 00 00 00` and `6A 00 8B 4B 08 51 D9 41 28`, read from the unpacked program): if they do not, JIP (or something else) is in,
   and the log says so. That makes a run prove which maths was at work.
