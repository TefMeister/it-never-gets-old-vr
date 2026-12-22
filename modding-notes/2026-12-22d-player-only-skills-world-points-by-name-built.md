# 2026-12-22 (late afternoon, 16:30): skills from 0 for the player ONLY, the world's SPECIAL points counted by name, two screen fixes: BUILT, never started

Session: /pd on the Build PC, Fable, no game running (Tefa: building only; a Silent Hill 2 window held the headset).
Everything here is `[compile-verified]` and `[inferred-static]` (read off the game's rebuilt source, fnv_decomp, and
the unpacked `FalloutNV.exe` 1.4.0.525 with `tools/core_rules/exe.py`) unless a line says otherwise. The new pair is
installed in the mod folder `It Never Gets Old - Core Rules` (ticked in `TTW VR - MCP` only); the pair that ran this
afternoon is kept in the builds folder under `it-never-gets-old-vr/core-rules/2026-12-22a-...`.

## 1. F-513 / FO-042: why every Raider read 0, and the fix

**How the game makes a skill** `[inferred-static]`:
- The formula is "the skill's base + the governing stat x `fAVDSkillPrimaryBonusMult` + Luck x
  `fAVDSkillLuckBonusMult`" (`CalcSkillBase` 0x00643C20, `GetSkillAttributeAndBase` 0x00643BF0), plus
  `fAVDTagSkillBonus` for a tag skill of the actor's class.
- **A non-player character without numbers of its own is MADE from it once**: `TESNPC::InitValues` (0x00603BE0) runs
  the two formula parts itself (CALLs at 0x00603E24 and 0x00603E58, the tag bonus at 0x00603E97) and stores the 14
  results in the character's record. That is why the Raider read Guns 0 with our settings at 0, and why putting a
  multiplier back in the running game changed nothing (the stored number is read, not worked out again).
- **The player's skill is worked out on EVERY read**: `PlayerCharacter::GetPermanentActorFloatValue` (0x0093AD60) =
  step 1 `AiFormulas::AVDeriveSkill(player, skill, base only)` (0x00643C90) + step 2 the player's own points (virtual
  0x48C: level-ups, books, quests) + step 3 the modifier pool. The current value goes the same way through the actor
  value's own "work it out" function (0x00643BD0, a two-argument wrapper that calls 0x00643C90).
- `AVDeriveSkill` has exactly four CALLs in the whole program and its address is held nowhere as data:
  0x00643BDE (the wrapper), 0x007DFB76 and 0x007DFBAA (the Pip-Boy's skill page, for the "(+)" mark), 0x0093ADAC (the
  player's permanent value).

**The fix (the add-on's lever 8):** all four CALLs go through our own function. It asks the game's sum first, then
answers **0 when the one asking is the player** (the player's value owner, player + 0xA4) and the game's own number
for everyone else. *This runs at step 1 of 3; the thing to change is decided at step 1; nothing after it writes the
sum again.* Because the player's sum is worked out on every read, no "do it again when a stat changes" is needed: a
later Strength point cannot bring skill points back. It logs the game's sum and the 0 once per skill, and the first
few sums of other actors passed on untouched, so one run proves both sides.

**Out of the plugin:** the 14 `fAVDSkill...Base` settings, `fAVDSkillPrimaryBonusMult`, `fAVDSkillLuckBonusMult`,
`fAVDTagSkillBonus`. `build_plugin.py` now refuses any setting whose name begins `fAVD`. The plugin is 7 records:
level cap 50 (two records), `iLevelUpSkillPointsBase` 6, `fBookPerkBonus` 1, three perks not takeable.
`check_plugin.py`: every check passed `[verified-numerically]`.

Not looked at: whether `TESNPC::InitValues` ever runs for the player's own record. It should not matter: what it
stores is not part of the player's sum above `[hypothesis]`; the new character's "every skill 0" on the next start
settles it.

## 2. F-512 / FO-041: the SPECIAL screen showed 0 as 1

`CharGenMenu::SetDisplayString` (0x007545A0) keeps the number it SHOWS in 1..10 for the SPECIAL screen
(`push 10; push 1` at 0x007545FC, then min/max). The add-on writes one byte (0x007545FF: 1 -> 0) after checking the
four bytes are the game's own. The same function serves all six places the screen draws a value. What the screen
WRITES was already right.

## 3. Rule 5 made safe: a SPECIAL screen that closes without its points loses nothing

Points now stay "waiting" while the screen is up. When no menu is open again, the add-on compares the seven stats
together with what they were when it opened the screen: only the rise counts as given. Points left over come again
after about 150 rule checks (not at once, so a screen that cannot open does not loop).

## 4. FO-036: ⚠️ the afternoon's reading was read the wrong way round, and the fix for it

The 15:00 note (2026-12-22c) says: "with Nerd Rage on, permanent Strength stays 0, so the overflow is a plain check on the
permanent value passing 10". `[disproved 2026-12-22 late afternoon, static]` **The reading is right, the conclusion is not:**
bobbleheads, implants, both spines and both ant perks give their point in exactly the same way Nerd Rage does, as a
lasting ability (`tools/core_rules/perm_stats.py abilities`: `BobbleStrength` Strength +1, `ImplantStrengthBoost`
+1, `NVDLC03ReinforcedSpineStrBoostAE` +2, ... beside `PerkNerdRage` Strength +10). No script line writes a stat for
any of them. So the game counts NONE of the world's points as permanent: a check on the permanent value would never
see a bobblehead. Two things followed that were wrong as built at 15:00:
- the skill ceiling (rule 6) read only the permanent value, so a bobblehead would not have raised a ceiling;
- "room for a SPECIAL point" read only the permanent value, so level points could fill a stat to 10 with the world's
  points wasted on top.

**Built instead (the add-on's lever 9): the world's points are counted by name.**
- An ability the player has sits in the ability list of the player's base record (`Actor::AddSpell` 0x008C32F0 adds
  to "base form + 0x7C"; a perk's ability goes the same way, `BGSAbilityPerkEntry::ApplyPerkEntry` 0x005E9EE0 calls
  the actor's add-ability virtual). The add-on walks that list at every rule check and adds up the 18 known sources
  (`WORLD[]` in the source: 7 bobbleheads, 7 implants, 2 ant perks, Spineless +1, Reinforced Spine +2). 16 of them
  are FalloutNV.esm's (load index 00, so the id is whole); the two spines are told by id AND the name of the file
  that made them (form + 0x10 -> file, name at + 0x20).
- `tools/core_rules/check_world_sources.py` reads the list out of the source and checks each line against the
  winning record (right name, a lasting ability, exactly that stat and that many points, never ending): all 18 as the
  records say `[verified-numerically]`. It also prints every OTHER lasting ability that adds to a stat (Nerd Rage,
  Solar Powered, Night Person, the 8-ball, Small Frame, Alertness, Walker Instinct, Atomic!, Early Bird,
  Claustrophobia, Clover, Cross): none of them is a world source.
- **The overflow:** where the player's own points + the world's points pass 10, the surplus comes off the player's
  own points and waits as free SPECIAL points; the screen of rule 5 offers them. Same result as "the world point
  becomes a free point", in either order of building. *It runs in the main loop after every writer; the stat is
  decided by the writers before it; it measures, acts (the same `SetAV` rule 4 uses, seen working in the 15:00 start) and
  measures again, and counts nothing if the stat did not move as asked.*
- The skill ceiling and "room for a point" now both read own + world.

**Known rough edge:** the SPECIAL screen itself still shows only the player's own points and lets a point go into a
stat the world has already filled. The overflow hands that point straight back with a message and the screen comes
again. Nothing is lost; making the screen show own + world is a later step.

## 5. Checks, and what the next desk start has to show

`check_addon_sites.py`: 26 spots, all as expected (the 4 skill-sum CALLs, that they are ALL its callers and nothing
holds its address as data, the screen floor's bytes, the base-record function, the ability list's place).
`core-rules\build.bat`: no warnings. `[compile-verified]`: nothing below has run.

In `ngo_core_rules.log` after one start:
1. `lever 8: 4 of 4 calls of the skill sum go through us`, then one line per skill `the player's Guns: the game's
   own sum N -> 0`, and `someone else's actor value ...: passed on untouched`.
2. The Raider (ref 0605235B) reads Guns 34 again; a new character reads every skill 0.
3. `lever 1: the SPECIAL screen's shown floor 1 -> 0`, and the screen shows 0 for a stat at 0.
4. `lever 9: on (18 world sources known ...)`. With a bobblehead's ability added from the console
   (`player.addspell 000630E5`): `the world's points: 0 0 0 0 0 0 0 -> 1 0 0 0 0 0 0 (... has: BobbleStrength )`.
   With own Strength 10 on top: `Strength own 10 + world 1 = 11: own -> 9, 1 free point(s) wait now`, the message,
   then the SPECIAL screen with 1 point.
5. A Perception skill's ceiling with own Perception 2 + the Perception bobblehead = 30, not 20.
6. A SPECIAL screen closed by force: `the SPECIAL screen closed: 0 of N point(s) placed`, and it comes again.

## 6. Not done in this session

The implant clinic's "already at 10" line (its dialogue conditions were not read; with the overflow it matters only
when a stat is 10 from the player's own points alone, and then the overflow would free a point anyway if the clinic
let the implant through), the level-up screen refusing points above the ceiling (banked today), the reader's three
files (armor pool, 32 books per skill, kNVSE), EVP's room places, the proposals for Tefa, F-514's dump.

For the engine library: *in this engine a lasting ability's bonus lives in the same pool as a timed boost; "permanent"
means only what was written into the base value. Tell sources apart by which ability it is, never by the pool.*
