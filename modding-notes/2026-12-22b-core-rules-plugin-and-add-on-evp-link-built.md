# 2026-12-22 (afternoon): the core rules' plugin and add-on, and EVP's Fallout link, built with no game running

Session: /pd on the Build PC, Fable. The game was not started (Tefa: "please wait with game launch"). Every claim here
is `[compile-verified]` or `[inferred-static]` unless it says otherwise. The design and the desk-start checklist are in
`docs/core-rules.md` section 11; EVP's step is in `enhanced-vr-presence` `docs/PORTING.md` ("Fallout (TTW VR): step 1").

## What exists now

- `tools/core_rules/build_plugin.py` -> `build/It Never Gets Old - Core Rules.esp` (24 records), checked by
  `check_plugin.py` `[verified-numerically]`.
- `core-rules/ngo_core_rules.cpp` -> `ngo_core_rules.dll`: seven rules; `check_addon_sites.py` checks its 15 spots
  against the unpacked program `[verified-numerically]`.
- `evp/ngo_evp.cpp` -> `ngo_evp.dll`: the heartbeat and the body hold for the fly camera.
- `tools/core_rules/exe.py`: reads the UNPACKED game program (`dis`, `refs`, `calls`, `str`, `setting`, `bytes`).
  ⚠️ The Steam folder's `FalloutNV.exe` is scrambled on disk; the readable copy is
  `D:\claude video game stuff\unpacked\fnv\FalloutNV.exe.unpacked.exe` (the plain `FalloutNV.exe` beside it is the
  scrambled one too).
- Both mods are in `C:\Modlists\TTW VR\mods\` (`It Never Gets Old - Core Rules`, `It Never Gets Old - EVP link`), in
  no profile, unticked.

## Engine facts found (FalloutNV.exe 1.4.0.525; fnv_decomp + the unpacked program) `[inferred-static]`

- **The SPECIAL floor of 1 is a flag.** `ActorValue::ClampValue` (0x0066F190) clamps a SPECIAL stat to 1..10 only
  when the stat's info object carries flag 0x8000; without it the floor is 0. The info objects: table at 0x011D61C8
  (77 pointers), flags at +0x44. Carry weight, action points, melee damage read the clamped value
  (`GetActorValueFloatByIndex`), health and fatigue clamp the permanent value the same way. This is why the morning's
  live reading saw "0 treated as 1".
- **Skill points per level-up:** `GamePlayFormulas::GetLevelUpSkillPoints` (0x00648BC0) is 10 + Intelligence x 0.5,
  fixed in code (odd Intelligence gets its half on even levels); `LevelUpMenu::Create` calls it at 0x00784EE3, then
  the perk entry point 10 (Educated, +2) at 0x00784F01, then stores the number in the menu (+0x5C).
  `iLevelUpSkillPointsBase` is not read there. ❓ TTW sets that setting to 8, so something of TTW's may patch the
  sum; our step runs after it either way.
- **One door for the tag and SPECIAL point screens:** `CharGenMenu` creation wrapper 0x007062A0
  `(type 0 SPECIAL / 1 tag skills, points, only add, show tagged)`, called from exactly 8 places, all script commands:
  AddSPECIALPoints (0, n, 1, 1) at 0x005D7340, SetTagSkills (1, n, 0, x) at 0x005D73B4, AddTagSkills (1, n, 1, 1) at
  0x005D7420, ShowCharGenMenu (0, n, 0, 1) at 0x005D72E0, and the "mod values" pair.
- **The start screens are script commands:** ShowSPECIALBookMenu (execute 0x005CEFE0, command table slot 0x01195568)
  and ShowLoveTesterMenu (0x005CF5E0, slot 0x011963C8). A command table entry is 0x28 bytes: long name, short name,
  opcode, help, flags / parameter count, parameters, execute, parse.
- **Skill books:** the teach code (around 0x00515100) reads the book's skill, asks the player's permanent skill
  (virtual +0x1C), skips teaching when it is 200 or more, else takes `fBookPerkBonus` (setting object 0x011C9284) as
  the points, runs perk entry point 11 on it (Comprehension: add 1), and adds them with the player's virtual +0x3A4.
  So in this list a book already gives 1, with Comprehension 2.
- **Skill derivation:** skill = base setting + floor(stat x `fAVDSkillPrimaryBonusMult`) + ceil(Luck x
  `fAVDSkillLuckBonusMult`) + the tag bonus for a tag skill of the actor's class (`AiFormulas::AVDeriveSkill`,
  0x00643C90). Both multipliers exist in the engine with no record in any master.
- **The game's own MenuMode test** is 0x0059C380 (parameter 0 = "any"; ❓ its inner call is named after the save / load
  screen in the rebuilt source, to be seen).
- xNVSE's co-save and message layouts were taken from xNVSE's own `PluginAPI.h` (github.com/xNVSE/NVSE), the console
  and messaging ones match the connector's working copy.

## What could not be decided without the game (all on the desk-start list)

Whether the start quests carry on when the baby book / Vigor Tester does not open; whether the SPECIAL point screen
lets a stat rise from 0; whether "do not teach" leaves the book in the bag; whether NPCs' skills move with the two
multipliers at 0; whether the body hold for EVP shows a wobble.
