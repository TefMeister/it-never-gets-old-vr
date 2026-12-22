# 2026-12-22 (evening, 18:10 to 19:00): the level-up screen refuses above the ceiling, the SPECIAL screen shows the world's points, the clinic sells at 10: BUILT, never started

Session: /pd on the Build PC, Fable, **no game running, nothing here has been run** (a Silent Hill 2 window held the
headset). Everything is `[compile-verified]` and `[inferred-static]` (read off the game's rebuilt source, fnv_decomp,
the unpacked `FalloutNV.exe` 1.4.0.525 with `tools/core_rules/exe.py`, and the game's two layout files read out of
`Fallout - Misc.bsa` with the new `tools/core_rules/bsa_read.py`; the layout files themselves are the game's and are
not in the repo). The new add-on is installed in the mod folder `It Never Gets Old - Core Rules` (ticked in
`TTW VR - MCP` only; the plugin is unchanged, 7 records). The 16:30 pair that was installed until now is kept as
build `2026-12-22b-... (never started)`, the new one as `2026-12-22c-screens-refuse-clinic-sells-at-ten (never
started)`, both in the builds folder under `it-never-gets-old-vr/core-rules/`.

## 1. Rule 10: the level-up screen refuses skill points above the ceiling (FO-034)

**How the screen works** `[inferred-static]`:
- `LevelUpMenu::Create` (0x00784C80): the points to hand out are worked out (the step rule 2 already owns, CALL at
  0x00784F01) and stored; then `InitLists` (0x00785540) makes one row per skill and cuts the points to "13 x 100
  minus everything the player has", so the screen never holds a point that fits nowhere.
- The layout file (`menus\levelup_menu.xml`) lets the Next button be pressed only when points used = points to hand
  out. **So a screen that refuses points must also hand out fewer, or the player is stuck on it.**
- Every row carries three numbers the layout reads: `_BaseValue` (what the player has), `_ExtraValue`,
  `_AddedValue` (given on this screen), and its own `_MaxValue` (100 in the file). The + arrow shows while
  base + extra + added < `_MaxValue` and points are left. The game's code reads `_MaxValue` too
  (`LevelUpMenu::PerkUpdateFunc`, 0x00786240, cuts a perk's previewed skill bonus at it).
- A click on an arrow, from the mouse, the game pad or a VR controller, ends in `LevelUpMenu::DoClick`
  (0x00785AA0), which first asks "is this arrow shown" (CALL at 0x00785BA2) and then counts and writes the point at
  once (the player's own points, virtual 0x394), so the permanent value read during the screen is already the new one.

**Built, three steps in the screen's own order:**
1. *When the screen is made* (rule 2's step, after the game's sum, before the store): points = 6 + carried; below the
   level cap they are cut to the room under all 13 ceilings together (`SkillRoom`); what does not fit is **carried**
   (`carrySkill`, kept in the co-save) and a message says so. The game's own cut (to 100 per skill) comes after and
   can only be the same or larger.
2. *When a row is filled in* (CALL at 0x00785653, after the game writes `_BaseValue`): the row's `_MaxValue` becomes
   the skill's ceiling. The layout then hides the + arrow at the ceiling by itself.
3. *When the + arrow is clicked* (CALL at 0x00785BA2, before the point is counted): at the ceiling the arrow counts
   as not shown. This is the one that holds even if a mod changes the layout file.

**At the level cap (50) none of it runs**: there is no later screen for carried points, so the screen works as
before (points above a ceiling are banked by rule 6 and come back when the stat rises). Carried points arrive on that
last screen too.

*Which step runs last:* step 3 is the last check before the write; nothing after it adds a point. The step that
decides how many points exist is step 1, and it is ours.

**The co-save record is version 2** (one more number at its end). A version 1 record loads as it is, carried = 0.

Decided by me, to be overruled by Tefa if wanted: points that find no room are carried to the next level-up, in
the spirit of "nothing is wasted". The other ways would be to lose them, or to let the game pick a skill.

## 2. Rule 11: the SPECIAL point screen shows own + world points (FO-036)

- The layout file (`menus\chargen\char_gen_menu.xml`) gives every stat row `_BaseValue`, `_ExtraValue` ("any value
  added by perks, chems, or other modifiers"), `_AddedValue`, `_MinValue` 1, `_MaxValue` 10. The + arrow shows
  while base + extra + added < 10 and points are left. `CharGenMenu::SetDisplayString` (0x007545A0) draws
  base + extra + added. **No code in the game writes a row's `_ExtraValue`** (the field's number is held at 0x011D9214 and used at
  three places: one sets that number up, the other two read the row's value), and what the screen writes back on Done is base + added (`CharGenMenu_SetAttributesFunc`, 0x00754460).
- Built: in `CharGenMenu::InitAttributeList` (0x007539A0) the CALL that draws each row's number (0x00753AE2) goes
  through us: the row's `_ExtraValue` gets the world's points for that stat (rule 9's count), then the game draws.
  So the screen shows own + world, the + arrow is gone where that is 10, and only own points are written.
- Rule 9's overflow stays as the net under it (a bobblehead picked up later, a layout file changed by a mod).
- Rough edge, the layout's own: `_MinValue` is 1, so a point put into a stat that then reads 1 cannot be taken back
  with the - arrow. Reset works.

## 3. Rule 12: the clinic sells an implant for a stat at own 10 (FO-036)

**Read first, as the last note asked:** it does need something. The clinic's doctor (000EC7A3) has, per stat, one
refusal with the condition `GetBaseActorValue <stat> == 10` and one offer with `< 10` (14 lines; four of them are won
by YUPTTW.esm). "Base" is the player's own points. With rule 9, own = 10 means the world has given that stat
nothing yet, so the implant would be refused for good and its point lost.

**Built:** once, after the game's data is loaded (xNVSE's "deferred init", before any dialogue can run), the add-on
looks the 14 lines up by id and changes the 10 in those conditions to 11 in memory: "== 11" is never true, "< 11"
always is. Data only, no code changed, and it is done on whatever record won, so a patch that overrides a line
later is still covered as long as it keeps the condition. The implant's point then meets rule 9: own 10 + world 1,
own goes to 9, one free point waits.

`tools/core_rules/check_clinic.py` reads the list out of the source and checks each line against the winning record
(the doctor's line, exactly one such condition, the right stat and operator), and prints every OTHER dialogue line
anywhere that compares a stat's own points with 10: none `[verified-numerically]`.

**Not established:** where the clinic limits the NUMBER of implants (in the plain game: by Endurance). It was not
found in the scripts by name. With own Endurance 0 the clinic may sell none; to read before the clinic is tested.
The condition's function number in memory is taken to be the file's number (277), `[hypothesis]`; the log line
"`N condition(s) changed`" settles it: 14 is right, 0 means the number is stored differently.

## 4. Checks

`check_addon_sites.py`: 43 spots, all as expected (17 new: the three CALLs go where the source says, the four game
functions the add-on calls begin with the game's own bytes, the two lists and the parent field are where the game
itself reads them, the function that draws the SPECIAL number reads `_ExtraValue`). `check_world_sources.py`,
`check_clinic.py`: all as the records say. `core-rules\build.bat`: no warnings.

## 5. What the next desk start has to show (in `ngo_core_rules.log`, beside the six lines of note 22d section 5)

1. At load: `lever 10: on (row on, + arrow on ...)`, `lever 11: on`, and `lever 12: 14 of 14 clinic lines found, 14
   condition(s) changed` with one line per condition.
2. A level-up (`player.advlevel`) with Perception 1 and Lockpick 10: `lever 10: level N, room under the ceilings R:
   G handed out, C carried`, one `the level-up row of ...: highest value 100 -> T` per skill, **no + arrow on
   Lockpick**, and the screen closes with all its points spent. With every stat at 0: `0 handed out, 6 carried`, the
   screen closes at once on Next, and the next level-up offers 12.
3. A game pad or controller press on + at a ceiling: `lever 10: + on Lockpick refused`.
4. The SPECIAL screen with a bobblehead held (`player.addspell 000630E5`): `lever 11: the SPECIAL row of Strength:
   own S, the world's points shown beside them 0 -> 1`, the screen shows S + 1, and at S + 1 = 10 no + arrow.
5. The clinic with own Strength 10 (`player.setav strength 10`): the doctor offers the Strength implant; after it
   `lever 9: Strength own 10 + world 1 = 11: own -> 9, 1 free point(s) wait now`.

**What would show the reading is wrong rather than a number needing a nudge:** a + arrow still showing at the
ceiling while the click is refused (the layout does not use the row's `_MaxValue` the way the file reads, or TTWVR
draws that screen from a layout of its own); a level-up screen that cannot be left (points handed out do not match
the room: `SkillRoom` and the rows disagree on which skills are shown); `0 condition(s) changed` (the function
number); a SPECIAL screen whose number does not move (the row is drawn before our write, or `_ExtraValue` is
reset by the layout).

## 6. Not done in this session

The reader's three files (armor pool, 32 books per skill, kNVSE), EVP's room places, the proposals for Tefa (starter
kit, traits, Educated, Tag!), F-514's shutdown dump, the implant count limit.

For the engine library: *this engine's menu layout files carry per-row limits (`_MaxValue`, `_ExtraValue`) that the
code obeys and seldom writes: a rule about what a menu accepts can often be made by writing those row numbers at the
moment the row is filled, with no layout file changed.*
