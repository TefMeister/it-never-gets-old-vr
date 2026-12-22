# Skill books: which copies can one playthrough really get (reader hand-back, 2026-12-22)

From: the background reader of the core-rules session. For: the modding lane (FO-030, `docs/core-rules.md` section 2).
Method: plugin data only, no game running. Everything below was read from the plugin files through the fnv-mcp
record index with `tools/core_rules/esm.py`; nothing was seen in the running game. So every finding is
`[inferred-static]` unless it says `[hypothesis]`. "Measured" here means: counted or decoded from the records by a
script. "Inferred" means: my reading of what the engine does with those records.

New read-only scripts (nothing existing was edited), in `tools/core_rules/reader/`:
- `rd.py ref|who|src|placed <id>`: one record, who names it, its script text, every placed copy of a base record.
- `links.py <ref>`: placed references that point at a reference by a link other than "enable parent".
- `reach.py <skill-books.json> [refs]`: door-graph check, which cells holding a book have a door chain from the
  two main worlds (5 seconds).
- `lvl.py <EditorID>`: a container or leveled list decoded all the way down, with its flags.

## The short version

1. **Every skill loses 1: the 13 "TTW" loose copies are a developer test room.** Cell `TTWTestRoy` "Roy Test Cell"
   holds 14 skill books (one per skill plus Big Guns) and has no door at all. Measured.
2. **Two more copies sit in door-less developer cells:** Barter in `Vault101Demo` (Fallout 3's old demo vault),
   Unarmed in `NVDLC01Toolbox` "Level Design Toolbox Cell" (Dead Money). Measured: no door, and no script names
   anything inside the demo vault.
3. **Barter was counted twice in Vault 101:** TTW's scripted book in the escape-night vault and the loose copy in the
   later "Trouble on the Homefront" vault are the same book: taking the first switches the second off.
4. **The two player homes are either/or** (Megaton house or Tenpenny suite): Speech was counted for both (really 1),
   and the "science theme" book is Energy Weapons in Megaton but Science in Tenpenny. So the totals differ by home.
5. **The overpass camp (Barter + Melee) looks dead in TTW:** TTW made the trigger that switches the camp on a child
   of a marker that only that same camp can switch on. A circle. Needs one look in the game.
6. **Two copies exist only on the violent Tenpenny Tower route** (the "attack" copies of the tower: Barter, Speech).
7. It was 10 switched-on-later copies, not 13.
8. **Honest Hearts crates:** each crate makes 2 random picks from 25 entries; only 2 of the 25 give books. On average
   a crate gives 0.24 books; four crates give none at all about half the time, and at most 16.
9. **Lonesome Road ending:** yes, 1 free SPECIAL point, and also **1 free extra tag skill** (matters for "no tag
   skills").

## 1. The loose copies that are switched on later (10, not 13)

The report has 10 placed copies with an enable parent and none that starts disabled by itself. Measured (a query over
`skill-books.json`).

| Skill | Copy | Where | What switches it on | One playthrough gets it? |
| --- | --- | --- | --- | --- |
| Barter | `fallout3.esm:045F2C` | `FFEnclaveCamp38` (wasteland) | `LDFFOverpassBattleEnableREF` | ⚠️ probably NOT in TTW, see below |
| Melee Weapons | `fallout3.esm:045F32` | same camp | same | ⚠️ same |
| Energy Weapons | `fallout3.esm:05B42D` | `zJuryStreetGrocer` "Gold Ribbon Grocers" | the gas trap `fallout3.esm:05B427` being destroyed | yes |
| Lockpick | `fallout3.esm:05B42C` | same shop | same | yes |
| Explosives | `fallout3.esm:0BC439` | `FranklinMetro02` "Falls Church/Mason Dst Metro" | `FranklinMasterLight`, switched on when the cell loads with the player at level 9 or higher | yes (from level 9) |
| Energy Weapons | `fallout3.esm:0A3641` | `MegatonPlayerHouse` | `HD01ScienceTheme` (buy the Science theme for the Megaton house) | only with the Megaton house |
| Speech | `fallout3.esm:0C90A5` | `MegatonPlayerHouse` | `HD01LoveTheme` (buy the Love Machine theme) | only with the Megaton house |
| Science | `fallout3.esm:094570` | `Tenpenny03Player` (Tenpenny suite) | `HD02ScienceTheme` | only with the Tenpenny suite |
| Speech | `fallout3.esm:0C901F` | `Tenpenny03Player` | `HD02LoveTheme` | only with the Tenpenny suite |
| Speech | `fallout3.esm:03E43A` | `FFSuperMutantCamp04` (wasteland) | the OPPOSITE of `MQ11EnclaveStructureMarker` | yes, with a gap, see below |

Details:

- **Overpass camp (Barter + Melee).** The marker `LDFFOverpassBattleEnableREF` starts disabled. One trigger
  (`fallout3.esm:0464A1`, script `LDFFOverpassBattleEnableSCRIPT`) switches it on when its area loads, if
  "The Waters of Life" is at stage 85 or later AND "Head of State" is finished (`getStage MQ05 >= 85 && getStage MS06
  >= 100`). In plain Fallout 3 that trigger is always present. **TTW's copy of that trigger adds an enable parent:
  `fallout3.esm:0C97ED`**, the marker that carries the Enclave soldiers of this same fight. That marker starts
  disabled and is only switched on by the Vertibird landing (`GenericVertibirdLandingControlSCRIPT`), and the
  Vertibird landing triggers are themselves children of `LDFFOverpassBattleEnableREF`. So: camp needs trigger,
  trigger needs soldiers' marker, soldiers' marker needs camp. Nothing else names `0C97ED` (searched every script,
  quest, dialogue, terminal and every placed reference). Measured: the chain of records. `[hypothesis]`: that a
  trigger disabled through its parent never runs its "on load" block (that is how the engine normally behaves, not
  checked here). If so, the raiders, their loot and both books never appear in TTW.
  One look in the game settles it: with both quests done, go to the overpass, or ask the console whether reference
  `0464B6` (with TTW's load-order prefix for Fallout3.esm) is disabled.
- **Gold Ribbon Grocers (Energy Weapons + Lockpick).** Both books, three missiles and a mini nuke are the opposite of
  a gas trap: hidden while the trap exists, shown once it is gone. The trap's record ends in a "disable" stage when
  its health reaches 0 (its script damages it when shot, hit by fire or touched with a lit weapon). So: set off the
  gas (the shop's chain-reaction contraption does it) and the loot appears. No quest needed. Not exclusive with
  anything.
- **Player homes.** `HD01QuestScript` / `HD02QuestScript` switch a theme's marker on when the player owns that
  theme, and switch the other themes off when a new one is bought. A book already picked up stays picked up, so one
  home can give both its Science-theme book and its Love-theme book (buy one theme, take the book, buy the other).
  But the two homes exclude each other (Megaton house for disarming the bomb, Tenpenny suite for blowing it up).
  `[inferred-static]` for the scripts; that the homes exclude each other is game knowledge, not read here.
  **Megaton: +1 Energy Weapons, +1 Speech. Tenpenny: +1 Science, +1 Speech.**
- **Super mutant camp Speech book.** It is the opposite of the marker for the Enclave's structures around the
  purifier: present from the start, hidden when quest `MQ11LD` switches that marker on (the build-up to "Take it
  Back!"), back again when Broken Steel's "Death From Above" (`DLC03BS1`) switches the marker off. Obtainable in
  every playthrough; just not during that window.

## 2. Copies on people and in containers

People (all five holders stand in cells the door check reaches):

| Holder | Book | Where | Notes |
| --- | --- | --- | --- |
| `DerekPacion` "Derek Pacion" | Melee Weapons (Grognak) | wasteland, placed `DerekPacionRef` | ⚠️ **essential in TTW and a child** (race `CaucasianChild`). Cannot be killed. No dialogue or script hands the book over (searched). So pickpocket is the only way, and whether a child can be pickpocketed is `[hypothesis]`: not checked. Treat as doubtful. |
| `Friendship01GhoulNPC` "Gallo" | Barter | `FriendshipMetro01` "County Sewer Mainline" | alive, not essential, 50 health: kill or pickpocket. Fine. |
| `ShalebridgeFFNoteGuy` "Ant Researcher" | Science | `ShalebridgeCavern01` "Shalebridge Tunnels" | health 0 in the record = a corpse to loot. Fine. |
| `DEADScientistLD01` "Dead Scientist" | Science | wasteland, `fallout3.esm:0CC274`, starts disabled | a corpse. Switched on by a walk-in trigger next to it (`LDScientistBombTrig`, script `LDScientistBomb01SCRIPT`): the player walks in, the body appears, an explosion plays 1.5 seconds later. No quest condition, the trigger is always there. Fine. |
| `BethRuinsLvlRaiderBoss` "Raider" | Survival | `zBethOffice02` "Bethesda Offices East" | built on a template but keeps its own inventory (template flags `025F`, "use inventory" not set), does not respawn. Kill and loot. Fine. |

Containers: 10 placed containers hold books (John's Treasure Box holds three: Melee, Guns, Survival). None starts
disabled, none has an enable parent, none respawns, all are in cells the door check reaches. Locks: John's Treasure
Box 75 with "John's Key"; the Driver's footlocker and the Scavenger's footlocker 100, each with its own key
(`FFWaste04DriverKey`, `ScavengerBarnKey`; where the keys are was not traced); three safes/footlockers at 50 without a
key. `DLC04MailboxDestroyedSmallGuns` is placed nowhere (already not counted). Sinclair's Bag is in the Sierra Madre
Vault: one visit only, as Dead Money goes.

## 3. The quest and script ones

- **CG02 (birthday Grognak, Melee):** the quest stage "Got Amata's present" does `player.additem BookSkillMelee 1`.
  Always given. When the childhood part ends the player's things are removed, and if the book is still unread it is
  put into the dresser of the player's room for the escape night (`CG04PlayerDresserREF.additem BookSkillMelee 1`).
  So it can be saved for later, but the vault is left for good soon after: missable.
- **MS03 (Wasteland Survival Guide): two books, both obtainable, NOT either/or.** Stage 84 "MS03c2 bonus
  completion" gives `BookSkillScience` (chapter 3, the RobCo task done WITH its optional part); stage 94 "MS03c3
  bonus completion" gives `BookSkillSpeech` (the Arlington Library task WITH its optional part). The plain
  completion stages 80 and 90 give no book. **`MS03ScienceBook` and `MS03MotivationalBook` are never handed out**:
  no script, dialogue, container or placed copy names them; they sit only in the catch-all list `Everything`. They
  are leftovers and stay out of the count.
- **`FFUndeworldParadiseLostBook` (Speech), `INFO fallout3.esm:0BA3DA`:** Tulip in Underworld, topic "What was this
  place before the Ghouls moved in?". The only condition is that Tulip is the speaker, and the line is flagged
  "say once". One book, any playthrough, as long as Tulip is alive.
- **New Vegas `INFO falloutnv.esm:0E42C4` (Science):** Ignacio Rivas at HELIOS One, quest "That Lucky Old Sun"
  (`VMS03`), topic "I diverted power to the grid." It needs two quest variables to say the power was sent to
  everyone (the "full region" choice), and it finishes the quest, so it fires once. **Route-specific:** any other
  power choice, or reporting to the NCR officer instead, gives no book.
- **`NVDLC03X13CompSwitchSCRIPT` (Sneak):** Old World Blues, X-13 stealth test. The first time the optional
  objective is completed the script puts one `BookSkillSneak` into the reward safe (`X13RewardSafeREF`); every
  later run puts a Stealth Boy there instead. One book.
- **`TTWBookSkillBarterVault101dScript` (Barter):** it belongs to a special book `TTWBookSkillBarterVault101d`
  placed in `Vault101d` (the vault of the escape night). Activating it gives a normal `BookSkillBarter` and
  **disables `BookSkillBarterVault101dMS16Ref`**, the loose copy in `Vault101dMS16` (the same room when the player
  returns for "Trouble on the Homefront"). One book, two chances to take it. The tally counted both: Barter -1.

## 4. The Honest Hearts workbench crate

`NVDLC02ReinforcedBoxWorkbenchCRAFTING` holds exactly one line: **2 x the list `NVDLC02WorkbenchStorageCRAFTING`**.
That list: 25 entries, chance none 0, flags = "calculate from all levels" + "calculate for each item in count";
**"use all" is NOT set**. Measured (`lvl.py`). Inferred from how such lists work: the crate rolls the list twice, and
each roll picks ONE of the 25 entries.

The 25 entries: 23 are junk and supplies (healing powder, datura root, knives, Wonderglue, leather belts, fission
batteries, drained energy cells). Two give books:
- entry 24: **2 x `SublistSkillBooksNoncombatl100`**, each a random pick from seven skills: Barter, Lockpick,
  Medicine, Repair, Science, Sneak, Speech (the same skill twice is possible);
- entry 25: **1 x `BookSkillScience`** directly.

So one crate: each of its 2 rolls has a 1 in 25 chance of 2 random books and a 1 in 25 chance of 1 Science book.
- most likely: **0 books** (85% of crates);
- average: **0.24 books per crate**, about 1 book over all four crates;
- maximum: 4 per crate, 16 over the four;
- all four crates together give no book at all 51% of the time.
Skills possible: the seven above; Science is the most likely. Never Energy Weapons, Explosives, Guns, Melee,
Survival, Unarmed. The four crates are in Stone Bones Cave, Cueva Guarache, Fallen Rock Cave and Angel Cave, all
reachable, none respawning. The other book lists (`SublistSkillBooksAll100`, `SublistSkillBooksCombat100`,
`LootSkillBooks05`) are used by nothing: confirmed again.
For an exact 100 this crate line must become fixed books (or none): as it stands it is pure luck, and a reload
before opening the cave changes it.

## 5. Copies in cells a player cannot enter (out of the count)

`reach.py` built the door graph (2,883 load doors) from the Mojave and the Capital Wasteland. Cells holding a book
that no door chain reaches:

| Cell | Copies | Verdict |
| --- | --- | --- |
| `TTWTestRoy` "Roy Test Cell" (TTW) | 14: one each of the 13 skills, plus Big Guns | test room, no door at all. **OUT: -1 on every skill.** These are the "TTW 1" copies in the origin count. |
| `Vault101Demo` "Vault 101" (Fallout 3) | Barter `fallout3.esm:019CE6` | the old demo vault: no door, and no script names its start marker. **OUT: Barter -1.** |
| `NVDLC01Toolbox` "Level Design Toolbox Cell" (Dead Money) | Unarmed `deadmoney.esm:006CCA` | level designers' parts bin, no door. **OUT: Unarmed -1** (this was Dead Money's "second" Unarmed copy). |
| `NVDLC03X13`, Big MT ruins (Old World Blues) | Sneak, Science | false alarm: Big MT is entered by a script teleport, not a door. They stay in. |

Not unreachable, but conditional:
- **`Tenpenny02Attack` (Barter `fallout3.esm:04BDFC`) and `Tenpenny03Attack` (Speech `fallout3.esm:04DDA0`).** These
  are the "attack scene" copies of Tenpenny Tower. The tower's doors lead there only after the player opens the
  metro door for Roy Phillips' ferals (`MS12DoorToggle.disable`), and lead back to the normal tower once the fight is
  over and some days have passed (`MS12FinScript`). A player on that route can take the normal tower's two books
  first and the attack copies after: 2 extra. A player on any other route never sees these two.

Everything else (all other loose copies, including the ones in nameless wasteland cells) has a door chain. The door
check does not prove a spot inside a cell can be walked to, and it does not see places that lock behind a quest.

Side note for whoever regenerates the report: the `skill_name` field in `skill-books.json` is wrong (it looks the
skill up in the wrong table, so Speech shows as "Luck", Science as "Charisma"). The `skill` number and the tools'
printed tables are right.

## 6. Lonesome Road: a free SPECIAL point at the end?

Yes. Quest `NVDLC04GenericPerkQUEST`:
- **stage 40** ("Triggered by all four endgame Perks"): `AddSpecialPoints 1`, the game's own "pick a stat" screen.
  TTW's version wraps it: only if at least one of the seven stats is below 10 (permanent value); with all seven at 10
  the point is simply not given.
- **stage 41** (same trigger): **`AddTagSkills 1`**, a free extra tag skill. This collides with "no tag skills":
  with the tag bonus at 0 it does nothing, otherwise it is +15 to a skill of the player's choice.

The four ending perks (The Bear-Slayer, Scourge of the East, Dead Man's Burden, Divide Survivor) exclude each other
and each fires both stages, so it is 1 point and 1 tag per playthrough whatever the ending. Because the screen lets
the player choose the stat, this point already fits FO-036 (never wasted on a full stat). The separate "Lonesome
Road" perk given at Ulysses' Temple (`NVDLC04UlyssesLootTriggerSCRIPT`) is a different thing. No other script in
that add-on changes a player stat (searched for ModAV, SetAV, ForceAV, AddPerk and menu calls).

## Corrected table

Certain corrections: test room -1 on all 13; Barter -1 demo vault and -1 Vault 101 double count; Unarmed -1 toolbox
cell; Speech -1 (one home only); Energy Weapons or Science -1 (one home only).

| Skill | Was | Megaton house | Tenpenny suite | Still doubtful inside that number |
| --- | --- | --- | --- | --- |
| Barter | 35 | 32 | 32 | 1 overpass camp (probably dead in TTW), 1 Tenpenny attack copy (violent route only) |
| Energy Weapons | 33 | 32 | 31 | |
| Explosives | 33 | 32 | 32 | |
| Guns | 33 | 32 | 32 | |
| Lockpick | 33 | 32 | 32 | |
| Medicine | 33 | 32 | 32 | |
| Melee Weapons | 33 | 32 | 32 | 1 overpass camp, 1 on Derek Pacion (essential child) |
| Repair | 33 | 32 | 32 | |
| Science | 35 | 33 | 34 | 1 from Ignacio (one HELIOS choice only) |
| Sneak | 35 | 34 | 34 | |
| Speech | 34 | 32 | 32 | 1 Tenpenny attack copy (violent route only) |
| Survival | 32 | 31 | 31 | |
| Unarmed | 34 | 32 | 32 | |
| **All** | **436** | **418** | **418** | 5 doubtful copies: 413 if all five are out |

Without the doubtful ones: Barter 30, Melee Weapons 30, Speech 31; the rest as in the table.
The Honest Hearts crates are not in these numbers (random, 0 to 16, about 1 on average).

A nice side effect: once the test room is out, ten of the thirteen skills land on 32 (Fallout 3's 25 minus a few,
plus New Vegas's 4, the add-ons and the recipe). Survival is the short one (31), Science and Sneak the long ones.

## Still open (needs the game, one look each)

1. The overpass camp: do the raiders and the two books appear in TTW after "The Waters of Life" stage 85 and "Head
   of State" are done?
2. Derek Pacion: can his Grognak be pickpocketed?
3. The crate rolls: does a fresh crate really hold mostly no book (open the four caves on a test save)?
