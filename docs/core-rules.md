# The core rules of our Fallout: what must survive every mod and VR update

Started 2026-12-22 (Build PC, Fable, desk work, no game started). This file is the design and the counted facts behind
it. Every number here was read from the plugin files of the profile `TTW VR` (TTW 3.4 + YUP TTW, 27 plugins) with the
scripts in `tools/core_rules/`; nothing was checked in a running game yet, so every count is `[inferred-static]`
unless it says otherwise.

## Tefa's words (2026-12-22, word for word)

> ok, i'll write down the core of what i want to do with Fallout, something that has to survive all the mod updates and
> newer VR mod versions. the game to have the SPECIAL stats all start out as 1. and every SKILL the same. so for this i
> really need you to rummage through the game, and find out how many skill books the game has, so it is only ever
> possible to obtain 100 SKILL points for all skills, not a point more or less, considering that the player has to have
> COMPREHENSION perk, that gives 2 skill points instead of 1 (our value). so with the level cap of 50, every level must
> give the player 1 SPECIAL point to distribute, INTENSE TRAINING perk must have 13 ranks so each 7 SPECIAL stats can be
> raised to 10 - actually this one, i'm not sure, if you can find info on how many permanent SPECIAL points the game
> gives the player, these numbers have to change, the idea is that to MAX out a character, player must do basically
> everything and find everything there is to do and find. then we need to make EVP work with Fallout today. this is a
> huge change to how the game works, i know. Also, Armor must now work as armor does in older video games, it gets
> depleted first, then health, tougher armor just means basically more extra health, degrades faster than armor does in
> normal game and has to be repaired more frequently after battles. and a simplified resources and crafting system,
> where every animal gives MEAT, LEATHER. SCRAP METAL, GUNPOWDER to craft bullets and shell, MEAT, VEGGIES AND FRUIT to
> cook, LEATHER, SCRAP METAL to fix and craft armor. we'll figure out the specifics for all that later. please start
> the long journey for that.

Feature IDs (FO-034 the skill ceiling and FO-035 starter items came with the answers, section 6): FO-029 SPECIAL from 1, FO-030 skills from 1 to exactly 100, FO-031 armor as extra health, FO-032 simple
resources and crafting, FO-033 the three mods Tefa named + the new TTWVR. EVP on Fallout is the existing FO-022.

**How it survives updates:** everything is our own mod on top (one plugin `It Never Gets Old - Core Rules.esp` at the
end of the load order for records, one xNVSE add-on of ours for what records cannot do). Nothing of TTW's, TTWVR's or
any downloaded mod is edited. After a TTW or mod update, `tools/core_rules/` is run again and compares the counts with
this file: a new or removed skill book or SPECIAL source shows up as a difference, and the numbers are re-balanced.

---

## 1. SPECIAL (FO-029)

### What the game gives for good today

| Source | Points | Which stat | Note |
| --- | --- | --- | --- |
| Start (TTW: the baby book / Doc Mitchell's machine) | 5 each + 5 to place = 40 | any | `VCG04ActivatorScript` sets all seven to 5 |
| Bobbleheads (Capital Wasteland) | 7 | one each | abilities `BobbleStrength` ... `BobbleLuck`, +1 each |
| New Vegas clinic implants | 7 | one each | perks `ImplantStrengthPerk` ...; the engine allows as many implants as Endurance (9 implants exist: 7 SPECIAL + Sub-Dermal Armor + Monocyte Breeder, so Endurance 9 is needed for all) |
| Old World Blues spine | 2 | Strength | Spineless +1, then Reinforced Spine +2 in its place |
| Those! (Capital Wasteland quest) | 1 | Strength OR Perception | Ant Might or Ant Sight, one of the two |
| Intense Training (level-up perk) | 10 ranks | any | TTW's version; opens the engine's own "add a point" screen |
| Almost Perfect (level 50 perk, TTW) | sets all seven to 9 | all | `DLC03CreatorQuest`; must go or it breaks the whole idea |
| No Weakness (level 44 perk, TTW) | lifts every stat under 5 to 5 | all | the same; must go |
| Lonesome Road ending | not found in the scripts | - | ❓ I remembered a free SPECIAL point there; no script line hands one out. To check in the game before it is counted. |
| Lucky 8-Ball (quest item) | +1 FOR GOOD once picked up | Luck | `[measured 2026-12-23]` corrected: the line that takes it away again is switched off in this list, so it is a 71st point nobody counted (deep check DC-004). `[disproved 2026-12-23]` "+1 while carried, not a permanent point" |

Not counted because they come and go: Solar Powered, Atomic!, Night Person, Nerd Rage, Alertness, Walker Instinct,
companion perks (Clover +1 Luck, Cross +1 Agility), clothing, drugs, food.

**Traits** change SPECIAL from the first minute and would break "do everything": Small Frame (+1 Agility for free),
Four Eyes, Claustrophobia, Early Bird, Hoarder, Hot Blooded. They need a rule (question 2 below).

### The arithmetic

All seven from 1 to 10 = **63 points**. Fixed points the world already hands out, with everything found:
7 bobbleheads + 7 implants + 2 spine + 1 ant perk = **17** (18 if Lonesome Road really gives one).
So **46 points** are left for level-ups and perks. Levels 2 to 50 are **49 level-ups**.

**So one point on every level-up is already 3 too many, before Intense Training exists at all.** With the world's
sources kept, Intense Training is not needed; with 13 ranks of it the player would be 16 points over.

Also: the fixed points are tied to a stat. Strength gets 4 or 5 of them (bobblehead, implant, spine 2, maybe Ant
Might), every other stat 2 (Perception 3 with Ant Sight). A player who puts level points into Strength first wastes
them. The level-up screen has to refuse a point that could never be used (a stat may only be raised by level points up
to "10 minus what the world still holds for it"), or the player is told plainly.

### Ways to make it exactly 63 (Tefa picks; my advice first)

- **A (advice): world sources stay, level points fill the rest exactly.** 46 points over 49 level-ups: one point every
  level, except none on levels 2, 3 and 4 (the first hours are the weakest: fits "start at 1"). Intense Training is
  removed from the perk list. Maxing a character needs every bobblehead, every implant, Those!, Old World Blues and
  level 50: "do everything, find everything".
- **B: one point every level, no exceptions (49), and the world gives 14.** Three world points are taken away (for
  example the spine's +2 becomes carry weight, and the ant perk loses its point). Simplest rule to explain.
- **C: Tefa's first shape, 49 level points + 13 Intense Training ranks = 62, +1 from somewhere, and the world gives
  none.** Bobbleheads and implants would have to give something else. Throws away the reason to hunt them.

### What changes in the game for it

- Start: all seven set to 1, no points to place (our override of the two start scripts' numbers, or our add-on setting
  them after the start screen). ⚠️ Everything that hangs on SPECIAL starts tiny: health 20 x Endurance, carry weight
  150 + 10 x Strength = 160, action points 65 + 3 x Agility. That is the point of the idea, but the first hours will
  be brutal; health and carry weight formulas are single game settings if they need a cushion.
- A point per level-up: the engine has no setting for it. Our add-on opens the engine's own "add one SPECIAL point"
  screen (the one Intense Training uses) at each level-up. ❓ to prove in the game.
- Almost Perfect and No Weakness removed from the perk list (records in our plugin).
- Implants: the "as many as your Endurance" limit stays true to the idea (Endurance 9 needed for all nine).
- Level cap: Tefa's 50. The files carry two records named `iMaxCharacterLevel` (30 in FalloutNV.esm, 60 in
  TaleOfTwoWastelands.esm) and a script that reads it; which one the running game uses is ❓ to read live
  (`GetGameSetting iMaxCharacterLevel`). Our plugin sets 50 either way.

---

## 2. Skills (FO-030)

### The skills

13 skills in play: Barter, Energy Weapons, Explosives, Guns, Lockpick, Medicine, Melee Weapons, Repair, Science,
Sneak, Speech, Survival, Unarmed. Big Guns still exists as a leftover value: its one book lies in a TTW test room and
its bobblehead's skill line is commented out in TTW's script, so it is not part of the count.

Start at 1 each, end at exactly 100 each: **13 x 99 = 1,287 points** to hand out in total.

### Skill books: counted

17 book records teach a skill; 13 are the real ones (one per skill; TTW folded Fallout 3's books into New Vegas's).
Copies a player can get, all one-time (no respawning container, no shop, no random loot hands them out:
the random list `LootSkillBooks05` is used by nothing):

| Skill | Lying loose | In a container | On a person | Quest / script | Old World Blues recipe | Total |
| --- | --- | --- | --- | --- | --- | --- |
| Barter | 32 | 0 | 1 | 1 | 1 | 35 |
| Energy Weapons | 30 | 2 | 0 | 0 | 1 | 33 |
| Explosives | 31 | 1 | 0 | 0 | 1 | 33 |
| Guns | 30 | 2 | 0 | 0 | 1 | 33 |
| Lockpick | 32 | 0 | 0 | 0 | 1 | 33 |
| Medicine | 32 | 0 | 0 | 0 | 1 | 33 |
| Melee Weapons | 29 | 1 | 1 | 1 | 1 | 33 |
| Repair | 31 | 1 | 0 | 0 | 1 | 33 |
| Science | 30 | 0 | 2 | 2 | 1 | 35 |
| Sneak | 30 | 3 | 0 | 1 | 1 | 35 |
| Speech | 31 | 0 | 0 | 2 | 1 | 34 |
| Survival | 29 | 1 | 1 | 0 | 1 | 32 |
| Unarmed | 32 | 1 | 0 | 0 | 1 | 34 |
| **All** | | | | | | **436** |

Plus **4 Honest Hearts workbench crates** (three survivalist caves and one more), whose loot list can hand out a
book picked at random from seven skills (Barter, Lockpick, Medicine, Repair, Science, Sneak, Speech) and names
Science once more directly; how many books a crate really gives is ❓ to read in the game. For "not a point more
or less" the random pick has to become fixed books. So about **440 books**.

Loose copies by origin: Capital Wasteland 21 to 25 per skill, Mojave 4, Dead Money 1 (Unarmed 2), Lonesome Road 1, Old
World Blues 1 for Science and Sneak, TTW 1 or 2. This matches what players know (25 per skill in Fallout 3, 4 in New
Vegas), which is a good sign the count is right.

Still to be settled one by one before the number is final (`reports/core-rules/skill-books.json` has every copy with its
place):
- 13 loose copies are "switched on later" by a quest or event (for example the Enclave camp at the overpass battle):
  can every one really be reached in one playthrough?
- Copies on people (Derek Pacion, Gallo, the Ant Researcher, a dead scientist that starts switched off, a raider boss):
  killed or pickpocketed; is each one reachable without failing something else?
- Quest ones: the Vault 101 birthday Grognak, the Wasteland Survival Guide (two special books `MS03ScienceBook`,
  `MS03MotivationalBook` exist in a list only: likely either/or), Paradise Lost in Underworld, one New Vegas dialogue
  reward (Science), the X-13 safe (Sneak).
- Old World Blues recipes: each needs its one recipe item, which is used up, so one book per skill, once. (25 blank
  books each: enough ruined books exist.)
- Missable places (the Vault 101 copies, areas that lock after a quest): a player who misses one can never reach 100.
  That is the idea ("find everything"), but the truly unreachable ones must be taken out of the count or moved.

### What a book gives

Our value: 1 point, 2 with Comprehension (TTW already has the bonus setting at 1: `fBookPerkBonus`; the base value is
inside the engine, to be set by our add-on). 440 books x 2 = **880 points**, and only if Comprehension (level 4 perk)
is taken BEFORE the first book is read. A player who reads one book too early can never reach 100 in that skill. Fair
warning has to be on screen (our add-on can simply hold books unread until Comprehension is owned, or the 2 can be the
plain value and Comprehension something else: question 4).

### Everything else that raises a skill for good

| Source | Points | Note |
| --- | --- | --- |
| Skill bobbleheads (Capital Wasteland) | +10 x 12 skills = 120 | Survival has none; Big Guns's is dead |
| Operation Anchorage "Covert Ops" (all 10 intel cases) | +3 Lockpick, +3 Guns, +3 Science = 9 | |
| Wasteland Survival Guide ending perk | up to +6 and +6 (Science + Medicine, or Speech + Sneak) = 12 | which pair depends on how the player answered; smaller versions +2 / +4 |
| One Fallout 3 dialogue | +10 Speech | `INFO 05A648`, TTW's version; ❓ which talk it is |
| Tag skills | +15 x 3 at the start, +15 more with the Tag! perk | a setting (`fAVDTagSkillBonus`); my advice: 0, tags then mean nothing, or tags stay as a cheaper-to-raise mark |
| Traits | Skilled +5 everywhere, Good Natured +5 / -5 | same question as for SPECIAL |
| From SPECIAL itself | 2 points per point of the skill's own stat + half a point per Luck | ⚠️ the big one: raising SPECIAL from 1 to 10 would add about 22 points to EVERY skill by itself. For an exact 100 this link has to be cut (two engine settings, `fAVDSkillPrimaryBonusMult` and `fAVDSkillLuckBonusMult`, to 0) |
| Level-ups | today 8 + half of Intelligence per level (TTW's `iLevelUpSkillPointsBase` = 8), +2 with Educated | becomes a fixed number, below |

Old Fallout 3 skill perks (Gun Nut, Little Leaguer, Thief, Daddy's Boy, Scoundrel, Size Matters) are leftovers in the
files; no perk a player can take uses them any more. Temporary things (magazines, clothing, drugs, Impartial Mediation,
Broad Daylight, companions) are not counted: they do not raise the skill itself. ⚠️ The engine stops a skill at 100
including those, so a magazine at 95 wastes nothing permanently.

### The arithmetic

Needed: 1,287. Fixed sources with the numbers above: books 880 + bobbleheads 120 + Covert Ops 9 + Survival Guru 12 +
the Speech talk 10 = **1,031**. Left for 49 level-ups: **256 = 5.2 per level**.

So the shape is: **5 skill points on every level-up (245), Intelligence and Educated no longer change it, and the last
11 points come from tuning one fixed source** once the book list is final (for example bobbleheads worth 11 instead of
10 gives +12; or 6 points on five milestone levels). No skill overflows: the fullest one (Science) gets 35 x 2 + 10 + 3
+ 6 = 89 from the world, under 99.

Per skill the world gives between 64 (Survival) and 89 (Science); the player places the 5 per level where the world
gives least. The level-up screen should show "points the world still holds for this skill" so nobody overspends, or
the points are simply lost at 100 (the engine will not let a skill pass 100).

---

## 3. Armor as extra health (FO-031)

What the game does now `[inferred-static, from the game's rebuilt source (fnv_decomp) and settings]`: a hit is worked
out in one place (`HitData`, filled when a hit lands; `Actor::HitMe` applies it). Armor takes away its threshold (DT)
and resistance (DR), the rest goes to health; the armor piece loses condition by a share of the hit
(`fDamageToArmorPercentage` = 0.35). Each armor has a "health" number (its condition bar).

The shape that fits Tefa's words, using what is already there:
- **The armor's condition bar IS the armor.** A hit takes its full damage off the worn armor's condition first; health
  is untouched while any is left. DT and DR no longer reduce anything. Tougher armor = a bigger condition number.
- At 0 the armor is "broken": the hit's remainder and everything after goes to health. It stays worn (looks) but
  protects nothing until repaired.
- "Degrades faster, repaired more often" comes by itself: every hit eats it.
- Built as part of our xNVSE add-on at the point where the hit's damage is final and before health is taken
  (step order: 1 hit worked out, 2 OUR step moves damage to the armor, 3 health taken; ours is before the value is
  used, and it logs damage in, armor before/after, health damage out, so a run proves it).
- A HUD bar for armor is needed (TTWVR draws its own HUD: the left-hand vitals are his; ours would be our own element).

To decide later (Tefa said specifics later): the same rule for enemies and companions or the player only; helmets as a
second small pool or added to the body armor; power armor; what limb damage and poison do; how big the numbers are.

## 4. Simple resources and crafting (FO-032)

Only the frame for now: MEAT, LEATHER from every animal; SCRAP METAL + GUNPOWDER make bullets and shells; MEAT,
VEGGIES, FRUIT cook; LEATHER + SCRAP METAL fix and make armor. First desk job when it is picked up: list what every
creature drops today (their death lists), every recipe (676 in the files) and every food, to see what gets folded into
which of the six resources.

## 5. Questions for Tefa (numbered on the board too)

1. SPECIAL: way A (advice), B or C above?
2. Traits: gone entirely (advice: yes, they hand out free points), or kept without any SPECIAL / skill effect?
3. Tag skills: no bonus at all (advice), or something else?
4. Comprehension: stays "2 instead of 1" and books cannot be read without it (advice), or books always give 2 and
   Comprehension is dropped?
5. Is "skills no longer grow from SPECIAL" fine? (It has to be, for an exact 100.)
6. Armor: player only, or enemies and companions too?

## 6. Tefa's answers, 2026-12-22 (word for word) and what they change

> 16 does the game accept everything starting from 0? 17 keep ones without points 18 no tag skills only starter items
> 19 books can be read whenever, just comprehension is needed to get all the points 20 yes, skills can go up to 10
> points per i level of special - so to have 20 lockpick i would need 2 perception - and so for all governing skills.
> 21 everyone.

- **Traits (choice 2): DECIDED.** The traits that give or take SPECIAL or skill points go out of the list (Small Frame,
  Four Eyes, Good Natured, Skilled, Claustrophobia, Early Bird, Hoarder, Hot Blooded); the others stay.
  ❓ or keep those eight with the point part taken off and the rest of their effect left: to ask once.
- **Tag skills (choice 3): DECIDED, none.** No tag bonus, no Tag! perk. "Only starter items" (FO-035): ❓ a fixed
  starter kit for everyone, or picked by the player in place of the tag screen: to ask once.
- **Comprehension (choice 4): DECIDED.** Books can be read at any time: 1 point without the perk, 2 with it. Reading
  early loses that point for good; that is accepted, the perk is what makes 100 reachable.
- **Skills and SPECIAL (choice 5): DECIDED, and a new rule (FO-034): a skill can never be higher than 10 x its
  governing SPECIAL stat.** SPECIAL no longer hands out skill points; it is the ceiling. Lockpick 20 needs
  Perception 2. Governing stats as the game has them: Strength: Melee Weapons. Perception: Energy Weapons, Explosives,
  Lockpick. Endurance: Survival, Unarmed. Charisma: Barter, Speech. Intelligence: Medicine, Repair, Science. Agility:
  Guns, Sneak. Luck: none. So every skill at 100 needs six stats at 10; Luck's 10 is for the SPECIAL count only.
  To build: our add-on holds the ceiling everywhere a skill can rise (level-up screen, books, bobbleheads, quest
  rewards). ❓ a book or bobblehead used AT the ceiling: my advice is that it is not used up (the book stays in the
  bag, "you cannot learn more yet"), otherwise 100 becomes unreachable by accident.
- **Armor (choice 6): DECIDED, everyone:** player, companions, enemies, creatures with armor values.
- **SPECIAL way (choice 1): still open**, because of the new question "from 0?":
  - Skills from 0: certain to work, the game's own start script already sets every skill to 0. `[inferred-static]`
  - SPECIAL from 0: not proven. `[hypothesis]` the game treats 1 as the floor of a SPECIAL stat (its own penalties
    stop at 1, the screens show 1 to 10). One console line in the running game settles it
    (`player.setav strength 0`, then look at the Pip-Boy, carry weight and health).
  - The sums if 0 works: SPECIAL 7 x 10 = 70; the world gives 17; 53 left; one point on each of the 49 level-ups + 4:
    **Intense Training with 4 ranks** fits exactly, and no level is left without a point. Skills 13 x 100 = 1,300;
    the world gives about 1,031 minus the tag bonus (already not counted); about 269 for level-ups = 5 per level + 24
    from a small fix.
  - The sums if the floor is 1 (section 1 and 2 above): 46 level points for 49 level-ups, no Intense Training.

## 7. A world point for a stat that is already full is never wasted (FO-036, Tefa 2026-12-22)

> if any of the Special points are full - lets say a character builds up strength first, then gets a permanent point
> the game, then instead of it going to waste it must be usable somewhere else.

**DECIDED.** When a bobblehead, an implant, the spine or the ant perk would give +1 to a stat that already stands at
10, the player gets one free SPECIAL point to place instead (the same "add a point" screen as on a level-up).
What it changes:
- The worry in section 1 ("level points put into Strength first are wasted", a level-up screen that refuses points) is
  gone: the order in which a character is built no longer matters, the total is what counts.
- The sums stay as they are: every world point is worth exactly one point, wherever it lands.
- To build: our add-on watches the moment each of those 17 sources is given and checks the stat first. The implant
  clinic refuses a stat at 10 today (its dialogue checks it): that line gets our own version so the implant can still
  be bought. ❓ to read in the clinic's dialogue before building.
- ❓ The same for skills (a bobblehead's +10 at a full skill, a book at 100)? Asked on the board together with the
  "at its ceiling" question.

## 8. Read in the running game, 2026-12-22 (simulator, one run)

- The level cap in this list is 60 (`GetGameSetting iMaxCharacterLevel`). `[verified-live, n=1]` Ours will be 50.
- **SPECIAL from 0: the game takes the number but treats it as 1.** Strength set to 0 reads 0, yet carry weight stays
  at the value for Strength 1 and the value the game works with stays 1. `[verified-live, n=1]` So "from 0" would be a
  number on the screen whose first point does nothing; **the honest floor is 1**, and the sums of sections 1 and 2
  hold: 63 SPECIAL points, 17 from the world, 46 for level-ups (no Intense Training needed), skills 13 x 99.
  If Tefa wants the 0 anyway, our add-on would have to make 0 really count (carry weight, health and the rest worked
  out by us): possible, more work. Asked on the board.
- Detail: `modding-notes/2026-12-22-first-start-new-mods-core-rules-live-evp-fly-camera.md`.

## 9. The reachability check of the skill books (2026-12-22, the session's background reader; all `[inferred-static]`)

Full findings: `modding-notes/2026-12-22-reader-skill-book-reachability.md`. Second-hand until looked at in the game;
the points marked ❓ there need one look each. What it changes:

- **Obtainable skill books: 418, not 436** (413 if five doubtful copies are also out). Out of the count: 13 copies in
  a door-less TTW test room, 2 in other developer rooms, one Vault 101 Barter book counted twice, and the player
  homes' theme books (Megaton OR Tenpenny, never both).
- Per skill, with the Megaton house / with the Tenpenny suite: Barter 32 / 32, Energy Weapons 32 / 31, Explosives 32,
  Guns 32, Lockpick 32, Medicine 32, Melee Weapons 32, Repair 32, Science 33 / 34, Sneak 34, Speech 32, Survival 31,
  Unarmed 32. So the world is far more even than the first count said: 32 nearly everywhere.
- Doubtful: the two Enclave overpass-camp copies (TTW seems to have tied their switch in a circle, so they may never
  appear), Derek Pacion's Grognak (a child who cannot be killed; pickpocket only), two copies that exist only if the
  ghouls are let into Tenpenny Tower, and Ignacio Rivas's Science book (one of the HELIOS One endings).
- The Wasteland Survival Guide gives TWO books (Science and Speech), each for an optional objective, not either/or.
- **Honest Hearts crates:** 85 % of crates hold no book; on average the four crates give about one book in total, from
  seven skills at random. They become fixed in our plugin (or lose their books).
- **Lonesome Road does give one free SPECIAL point** (its end quest runs `AddSpecialPoints 1`; TTW gives it only while
  some stat is under 10) **and one free extra TAG skill** (`AddTagSkills 1`): the tag has to go with "no tag skills".
  So the world's SPECIAL points are **18**, not 17.

### The sums again (floor 1)

- SPECIAL: 63 needed, the world gives 18, **45 for the 49 level-ups** (one every level-up except four), no Intense
  Training. With a real 0 as floor: 70 needed, 52 left: one every level-up + Intense Training with 3 ranks.
- Skills: 1,287 needed. Books 418 x 2 = 836, bobbleheads 120, Covert Ops 9, Survival Guru 12, the Speech talk 10 =
  987. Left for level-ups: 300 = **6 skill points per level-up** (294) + 6 from a small fix. With the five doubtful
  copies out (826): 310, still 6 per level + 16. The exact last few points are set once the doubtful copies are
  looked at in the game and the crates are fixed.
- To settle exactness, the simplest lever is ours: our plugin can place or remove a handful of books so every skill
  has the same number (for example 32 each = 416), which also makes "find everything" fair across skills.

## 10. Tefa's second answers, 2026-12-22 (word for word): THE RULES AS DECIDED

> 10 start at 0 and make the game work with it. 11 we change them 12 one fixed kit for everyone, GOAT exam and Doc
> Mitchells TAG skills give 3 points to spend on SPECIAL instead, so intense training becomes just one perk 13 waits
> unused so the book can be sold 14 gan do that tomorrow, today we focus on only building because otherwise i let the
> whole usage for Fable go to waste. also EVP needs to be ported over to Fallout. please start all this in a new window

**This section wins over anything above it that says otherwise.**

1. **SPECIAL starts at 0, and 0 has to really count** (FO-029). The game alone treats 0 as 1 (section 8), so our add-on
   makes 0 mean 0: carry weight, health, action points, melee damage and everything else the game works out from a
   stat must be worked out from the real number. All seven from 0 to 10 = **70 points**.
2. **Skills start at 0** (the game does that by itself) and end at exactly 100: 13 x 100 = **1,300 points**.
3. **The traits that touch SPECIAL or skills are changed, not removed** (the point part goes, the rest of the trait
   stays or gets a new effect; each one to be proposed to Tefa).
4. **No tag skills. The G.O.A.T. exam and Doc Mitchell's tag screen give 3 points to spend on SPECIAL instead**
   (FO-038). **One fixed starter kit for everyone** (FO-035); what is in it: to propose.
5. **A book or bobblehead used while the skill is at its ceiling or at 100 waits unused** (it stays in the bag, so the
   book can be sold) (FO-034). A world SPECIAL point for a full stat becomes a free point (FO-036, section 7).
6. Skill ceiling 10 x the governing stat, books 1 point / 2 with Comprehension readable any time, armor rule for
   everyone, SPECIAL hands out no skill points: as in section 6.

### The sums as decided

- **SPECIAL, 70 points:** 49 level-ups (one point each, levels 2 to 50) + 3 from the start (in place of tags) + 18
  from the world (7 bobbleheads, 7 implants, spine 2, ant perk 1, Lonesome Road 1) = **70 exactly**.
  ⚠️ Tefa's "Intense Training becomes just one perk" was said from my earlier count (17 from the world). With Lonesome
  Road's point (found the same day, `[inferred-static]`) the sum is already 70 with NO Intense Training rank. One
  rank would be a spare point: harmless (a point with nowhere to go is never offered), and it makes up for one missed
  world source. Built as: Intense Training with 1 rank, as Tefa said; to confirm with him once.
- **Skills, 1,300 points:** books 418 x 2 = 836, bobbleheads 120, Covert Ops 9, Survival Guru 12, the Speech talk 10
  = 987; left 313 for 49 level-ups = **6 per level-up (294) + 19** from evening the books out (still open: the same
  number of books for every skill, placed by our plugin; asked, not answered yet).

## 11. What is built (2026-12-22 afternoon, no game started: everything `[compile-verified]` or `[inferred-static]`)

**The build plan, in order:** 1 the plugin (settings and perks) · 2 the add-on, first version (seven rules) · 3 one desk
start that proves both (the list below) · 4 the add-on, second part: the world-point overflow (FO-036), the implant
clinic's "already at 10" line, Intense Training's own screen · 5 the traits and the starter kit, once Tefa has picked
from a proposal · 6 the books evened out per skill · 7 armor as a pool (FO-031).

### The plugin: `It Never Gets Old - Core Rules.esp` (24 records)

Written by `tools/core_rules/build_plugin.py`, read back by `tools/core_rules/check_plugin.py` (walks the file on its
own and compares each perk with the master's record field by field: exactly one field differs in each)
`[verified-numerically]`. Its master list is TTW's own list + TTW. It carries: level cap 50 (both records named
`iMaxCharacterLevel`), `iLevelUpSkillPointsBase` 6, `fAVDTagSkillBonus` 0, the 14 `fAVDSkill...Base` settings 0,
`fAVDSkillPrimaryBonusMult` and `fAVDSkillLuckBonusMult` 0 (new records: no master has them, the engine knows the
names), `fBookPerkBonus` 1, Almost Perfect, No Weakness and (since section 12) Intense Training not takeable.

Found on the way `[inferred-static]`:
- **A book's value is already 1 / 2.** The engine teaches `fBookPerkBonus` points (TTW: 1) and Comprehension's perk
  adds 1 (its entry "add 1" on the book value). So "1 point, 2 with Comprehension" needs no add-on work; our plugin
  pins the 1 so a TTW update cannot move it.
- **Skill points per level-up are not a setting.** The engine's sum is fixed in code (10 + half of Intelligence), then
  the Educated perk adds 2. `iLevelUpSkillPointsBase` alone changes nothing, so the add-on sets the 6 (rule 2 below).

### The add-on: `core-rules/ngo_core_rules.cpp` -> `ngo_core_rules.dll` (xNVSE, 32-bit, C++)

Built with `core-rules/build.bat`, no warnings. `tools/core_rules/check_addon_sites.py` reads the addresses out of the
source and checks each against the unpacked game program: all 15 as expected `[verified-numerically]`. At run time each
rule checks again and switches itself off (with a log line) if another add-on already changed the spot.

| Rule | How | Where it runs in the game's own order |
| --- | --- | --- |
| 1 SPECIAL 0 really counts | the "never under 1" mark is taken off the seven stats (data, no code changed) | before every reader: carry weight, health, action points and melee damage all read through that one clamp |
| 2 skill points per level-up = 6 | takes the place of the perk step in the level-up screen | after the game's sum, in place of Educated, before the number is stored |
| 3 no tag skills; the start screens give 3 SPECIAL points | stands in front of all 8 calls that open the tag / SPECIAL point screen | G.O.A.T. and Doc Mitchell: 3 points, once per character; Lonesome Road's tag and the Tag! perk: nothing |
| 4 SPECIAL starts at 0 | takes the baby book's and the Vigor Tester's place in the command table | the screen does not open; all seven are set to 0, once, and held for a few seconds |
| 5 one SPECIAL point per level-up | main loop: level went up, no menu open -> the game's own "add SPECIAL points" screen | after the level-up screen has closed |
| 6 skill ceiling 10 x governing stat | main loop: what stands above the ceiling goes into a bank for that skill and comes back when the stat rises | after every writer (level-up screen, quests, bobbleheads, console) |
| 7 a book at a full skill waits unused | the game's "skill under 200?" check before teaching becomes "under its ceiling?" | before the book teaches; at the ceiling the game takes its own "do not teach" way |

State per save lives in xNVSE's co-save (level seen, points waiting, the two "once" marks, the 13 banks). A save made
before the add-on is taken as it stands: nothing is given back or taken.

⚠️ **Rule 6 is not quite Tefa's "waits unused" for bobbleheads and quest rewards:** those are scripts that add points
with no "use" to refuse, so their points go into the bank and arrive when the stat is high enough. Nothing is lost.
Books do wait unused (rule 7). The level-up screen still lets points be put above the ceiling; they are banked too
(the screen refusing them is a later step).

### What the first desk start has to prove (one start, new game, console)

1. The log `ngo_core_rules.log` shows every rule "on" and no "LEFT ALONE" (another add-on at one of the spots).
2. Rule 1: `player.setav strength 0`, then carry weight = 150 (it was 160 for Strength 1); health with Endurance 0.
   The Pip-Boy and the SPECIAL screens show 0 and let a stat be raised from 0.
3. Rule 4: the baby book / Vigor Tester does not open, the stats read 0 after it, and the start quest carries on
   (❓ the start scripts may wait for the screen: the log line and the next quest step tell).
4. Rule 3: at the G.O.A.T. (or Doc Mitchell) no tag screen; 3 SPECIAL points are offered once the menus are closed.
5. Rule 5 and 2: `player.rewardxp 2000`: the level-up screen offers 6 skill points; after it closes, one SPECIAL point.
   ❓ whether the game's "any menu open" test (called with 0) really means any menu.
6. Rule 6: with Perception 2, `player.modav lockpick 30`: Lockpick stops at 20, the log shows 10 banked; Perception 3
   brings 10 back.
7. Rule 7: a skill book at the ceiling stays in the bag (❓ the "do not teach" way was only read, not seen).
8. NPCs: one guard's Guns skill read before and after the plugin is ticked (❓ the two multipliers at 0 must not make
   every NPC a worse shot; NPCs carry their own numbers, to be seen).

### Not built yet, and why

- **FO-036, a world point for a full stat:** the add-on has to tell a bobblehead or implant from Nerd Rage, Solar
  Powered and the like (they also add to a stat while they last). One desk reading (what the game counts as
  "permanent" with Nerd Rage active) decides between watching the 18 sources by name and a plain "over 10" check.
- **Intense Training:** 1 rank in the plugin; whether its own screen works from 0 is seen in the desk start.
- **The implant clinic** refuses a stat at 10 in its dialogue: our own version of that line (FO-036), not started.
- **The eight traits, the starter kit, the books evened out:** proposals first (Tefa picks).
- **Educated** does nothing any more (rule 2): it needs a new effect or to leave the list. To ask.

## 12. Tefa's third answers, 2026-12-22 afternoon (word for word), and THE LIST OF WHAT NEEDS CHANGING LATER

> 11 yes 12 we'll change it - please log down everything that needs changing later 13 bobbleheads give perks that are
> otherwise unobtainable - needs thinking what 14 if intense training not needed drop it, same amount of skill books
> 15 print and save

- **11: the game may be started** for the desk start (section 11's eight checks).
- **12: Educated will get a new effect** (FO-040). What: open.
- **13: bobbleheads give perks that cannot be got any other way** (FO-039), instead of points. Which perk each one
  gives: needs thinking, with Tefa. ❓ To confirm once: all 20 bobbleheads (the 7 SPECIAL ones and the 13 skill ones),
  or only the skill ones the question was about.
- **14: Intense Training is dropped** (the plugin now makes it not takeable; done the same hour) **and every skill has
  the same number of books** (decided; the number and the placing are still to build).

⚠️ **13 moves the sums, and it touches 14.** As built today the sums count bobblehead points:
- SPECIAL: 49 level-ups + 3 at the start + 18 from the world = 70. If the 7 SPECIAL bobbleheads give perks instead
  of points, the world gives 11 and **7 points are missing**. Then Intense Training IS needed again (7 ranks), or the
  points come from somewhere else. So "drop it" holds only while the SPECIAL bobbleheads keep their point.
- Skills: bobbleheads were 120 of the 1,300 points. Without them: 313 + 120 = 433 for level-ups and books to make up
  (for example 8 per level-up = 392, the rest from the evened-out books).
Nothing is rebuilt for this until Tefa has said which bobbleheads change.

### Everything that needs changing later (one list; a line leaves it when it is built AND seen in the game)

| # | What | State | ID |
| --- | --- | --- | --- |
| 1 | Educated: a new effect (today it does nothing: skill points are a fixed 6) | BUILT 2026-12-23 (rule 18, section 24), installed in the test profile, never started: 1 extra skill point per level-up until 23 are given | FO-040 |
| 2 | Bobbleheads: a perk that cannot be got any other way, instead of points; 20 perks to think up | needs thinking with Tefa; which bobbleheads: to confirm | FO-039 |
| 3 | The sums, once 2 is settled: SPECIAL (maybe Intense Training back with 7 ranks), skill points per level-up, the books | waits for 2 | FO-029, FO-030 |
| 4 | The same number of books for every skill: 32 | BUILT 2026-12-23 (section 20), installed in the test profile, never started; 23 skill points are left to hand out (section 20): Educated gives them (line 1) | FO-030 |
| 5 | The eight traits that touch SPECIAL or skills (Small Frame, Four Eyes, Good Natured, Skilled, Claustrophobia, Early Bird, Hoarder, Hot Blooded): each gets a changed effect. And Logan's Loophole, which ends all points at level 30 | BUILT 2026-12-23 (section 24, the table in `traits-and-kit-proposal.md` part 1; Logan's Loophole off the list), installed in the test profile, never started | FO-029 |
| 6 | The starter kit, one for everyone: its contents; and the four free bonus packs offered after the vault | BUILT 2026-12-23 (rule 19 and the packs' menu, section 24), installed in the test profile, never started; the field repair kit joins it once it exists | FO-035 |
| 7 | A world SPECIAL point for a stat already at 10 becomes a free point | needs one reading in the game, then built | FO-036 |
| 8 | The implant clinic refuses a stat at 10: our own version of that line | BUILT 2026-12-22 evening (rule 12, section 15), never started | FO-036 |
| 9 | Lonesome Road's ending: the free point stays, its extra tag skill is already swallowed by rule 3; TTW's "only while a stat is under 10" check to be seen | to see in the game | FO-029 |
| 10 | The Tag! perk (level 16) does nothing any more: new effect or off the list | BUILT 2026-12-23: off the list (section 24), never started | FO-038 |
| 11 | Comprehension stays as it is (2 instead of 1); Retention, Swift Learner untouched | nothing to do, listed so it is not asked again | - |
| 12 | The level-up screen should refuse skill points above the ceiling (today they are banked) | BUILT 2026-12-22 evening (rule 10, section 15), never started | FO-034 |
| 13 | Quest skill rewards above the ceiling (Covert Ops, Survival Guru, the Speech talk): banked today | fine unless Tefa says otherwise | FO-034 |
| 14 | Perks that only made sense with the old numbers, to go through one by one: Almost Perfect and No Weakness (off the list, done), Intense Training (off the list, done; see 3), skill-check perks with high SPECIAL needs at low levels | READ 2026-12-23 (section 21): all 146 can be reached; one fault found, the level-up screen without a way out, fixed by rule 16, never started | FO-029 |
| 15 | The first hours at SPECIAL 0: health 0 x Endurance + level, carry weight 150, action points 65: whether the health and carry formulas need a cushion | to feel in the game (Tefa) | FO-029 |
| 16 | NPCs: the two skill multipliers at 0 and the floor of 0 apply to everyone; to see that enemies do not get weaker | desk check 8 | FO-030 |
| 17 | Armor as a pool for everyone | BUILT 2026-12-23 (rule 13, section 17), installed in the test profile, never started | FO-031 |
| 20 | What gave Damage Resistance or Damage Threshold and does nothing now: nine things to eat and drink (Med-X, Slasher, Battle Brew, whiskey, irradiated whiskey, two tequilas, Datura Hide, Nuka-Cola Quartz), Nerd Rage's +15, half of Atomic!, the small DR rewards (Barkskin, the Survival perks, Pitt Fighter, Superior Defender, two bobblehead extras). ⚠️ Corrected 2026-12-23: Toughness, Stonewall, the Sub-Dermal Armor implant and 11 more perks are NOT dead: they act through a perk step of their own, which rule 13 leaves alone `[inferred-static]` | BUILT 2026-12-23: the one rule, before the armor, the numbers as listed (rule 20, section 24), installed in the test profile, never started | FO-031 |
| 21 | The armor numbers, creatures and robots | BUILT, numbers agreed (`toughness-proposal.md`) and SWITCHED ON 2026-12-23, installed in the test profile, never started | FO-046, FO-048 |
| 18 | Simple resources and crafting | frame only | FO-032 |
| 22 | A perk pick that finds nothing to take: it is lost today; should it wait for the next level-up? | BUILT 2026-12-23: it waits for the next level-up (rule 17, section 24), never started | FO-029 |
| 23 | Impartial Mediation (+30 Speech at neutral karma) and Broad Daylight (+15 Sneak with the light on) at the skill's ceiling: rule 6 may bank their points and give them back each time they switch, with a message each time | to see in the game (section 21) | FO-034 |
| 19 | A HUD line for "points waiting in the bank" and for the armor pool | later | FO-034, FO-031 |

## 13. The first desk start, 2026-12-22 afternoon (three short runs, simulator): what is proven, what is not

The full account is `modding-notes/2026-12-22c-core-rules-first-desk-start-results.md`. In short `[verified-live 2026-12-22, n=1 each unless said]`:

| Rule | On the desk |
| --- | --- |
| 1 SPECIAL 0 really counts | ✅ carry weight 150 at Strength 0, health follows Endurance 0 |
| 2 six skill points per level-up | ✅ the game's 11 became 6, three level-ups |
| 3 no tag skills, 3 SPECIAL points instead | ✅ no tag screen; after the opening film the game's own SPECIAL screen came with 3 points |
| 4 SPECIAL starts at 0 | ❌ never ran as built (xNVSE runs commands from its own copy of the command table), ✅ after the fix: the two commands are taken at their own first bytes; a new character went 5 x 7 -> 0 x 7 with no screen |
| 5 one SPECIAL point per level-up | ✅ waits for the level-up screen to close, then the SPECIAL screen with the waiting points |
| 6 ceiling 10 x stat, with a bank | ✅ stops at the ceiling, banks the rest, gives it back when the stat rises |
| 7 a book at a full skill waits | ✅ stays in the bag; with room it teaches 1 and is used up |

**New character, read live:** all seven stats 0, every skill 0, health 100, carry weight 150, action points 65.

**Not proven yet:** that the start quest carries on past the baby book and the G.O.A.T. (the birth scene was not
played); the Pip-Boy's own pages at 0; Intense Training's screen (it is off the list anyway).

**Three things the start turned up:**
1. ❌ **NPCs lose their skills** (check 8, F-513). The same level 1 Raider: Guns 34, Melee 32, Unarmed 28, Explosives
   15, Sneak 19 without our plugin; all 0 with it. The plugin's "skills from 0" settings (the two multipliers, the base
   settings, the tag bonus) are the same sum NPCs without numbers of their own are made from. **So those settings must
   come OUT of the plugin, and "the player starts every skill at 0" must be done by the add-on, for the player only**
   (at the new game, beside rule 4: take the derived points off once; and keep SPECIAL from adding skill points to the
   player later, since the engine re-derives when a stat changes: to read in `AVDeriveSkill`'s callers first).
   Until that is built, enemies in the test profile are worse shots than they should be.
2. **The SPECIAL point screen shows a 0 as 1** (F-512). It writes the right number. The picture only.
3. **A SPECIAL screen closed without Done loses its points** (only a forced close does that today). Make rule 5 count
   points as given when the stats have risen, not when the screen opens.

**FO-036, the reading:** with Nerd Rage on, Strength reads current 10, permanent 0. ~~A timed boost is not
"permanent", so the overflow is a plain check on the permanent value passing 10. No list of sources needed.~~
`[disproved 2026-12-22 late afternoon]`: the bobbleheads, implants, spines and ant perks are lasting abilities exactly like
Nerd Rage, so the game counts none of them as permanent either. Section 14 has what was built instead.

**From the reader (static, `engine-research/2026-12-22-reader/`):** FO-037's cause is most likely kNVSE (it writes a
jump at the walk code's start; Titans needs kNVSE); the armor pool's hook is the health call inside `Actor::HitMe`
(0x0089B287), with JIP LN already sitting on the damage sum and the wear block; 32 books per skill is the cheapest
"same number for every skill" (416 books, about 11 small plugin edits).

**FO-039, answered 2026-12-22 (Tefa, word for word):** *"and if bobbleheads don't need changing, then they good as
they are"*. Read as (this session's reading): the bobbleheads keep giving their points, all 20, because the sums of
sections 10 and 12 work with them as they are; nothing about them is rebuilt, Intense Training stays dropped. If he
meant something else, the row comes back.

Confirmed by Tefa the same afternoon ("14 yes"): the bobbleheads keep their points, all 20.

## 14. Built 2026-12-22 late afternoon, no game started (`[compile-verified]`, `[inferred-static]`): what changed after the desk start

The full account, with every address: `modding-notes/2026-12-22d-player-only-skills-world-points-by-name-built.md`.

| What | Before | Now |
| --- | --- | --- |
| The player's skills start at 0 (F-513) | the plugin set the skill formula's settings to 0; every non-player character without numbers of its own is MADE from the same settings, so a Raider read Guns 0 | the settings are OUT of the plugin (7 records left). The add-on's rule 8 stands at the one function that works the formula out and answers 0 for the player alone. The player's sum is worked out on every read, so a later stat point cannot bring skill points back |
| The SPECIAL screen shows 0 as 1 (F-512) | the screen keeps the number it shows in 1..10 | one byte: 0..10 |
| A SPECIAL screen closed without "Done" | its points were gone | points count as given only by what the stats rose; the rest comes again |
| A world point for a full stat (FO-036) | not built; planned as "permanent value passes 10" | **rule 9: the world's 18 sources are counted by name** from the player's ability list. Own points + world points over 10: the surplus comes off the own points and waits as free SPECIAL points |
| The skill ceiling (rule 6) and "room for a point" | read the permanent value only: a bobblehead would not have raised a ceiling | read own + world |

**Why "by name":** the game keeps a bobblehead's +1 in the same place as Nerd Rage's +10; only points written into
the base value are "permanent" to it. `tools/core_rules/check_world_sources.py` checks the add-on's list of 18 against
the records and prints every other lasting ability that adds to a stat, so a source nobody listed is seen.

**Still rough:** the SPECIAL screen shows the player's own points only and lets a point go into a stat the world has
already filled; rule 9 hands it straight back with a message and the screen comes again.

**Not built yet:** the implant clinic's "already at 10" line (to read first: it may need nothing now), the level-up
screen refusing skill points above the ceiling (banked today), the traits, the starter kit, the books evened out, the
armor pool.

**The next desk start has to show** the six log lines of the note's section 5: the Raider's Guns 34 again, a new
character's skills all 0, the screen's 0, a bobblehead counted, the overflow freeing a point, a forced-closed screen
coming again.

## 15. Built 2026-12-22 evening, no game started (`[compile-verified]`, `[inferred-static]`): the two screens and the clinic

The full account, with every address: `modding-notes/2026-12-22e-level-up-screen-refuses-special-screen-shows-world-clinic.md`.

| What | Before | Now |
| --- | --- | --- |
| The level-up screen and the skill ceiling (rule 10) | let points go above the ceiling; rule 6 banked them | below the level cap the screen refuses: the + arrow is gone at the ceiling and a click there does nothing. The screen cannot close with points unspent, so it hands out only what fits under all the ceilings together; **the rest is carried to the next level-up** (a message says how many). At the level cap (50) the old way stays: there is no later screen, so points may go above a ceiling and rule 6 banks them |
| The SPECIAL point screen (rule 11) | showed the player's own points only and let a point go into a stat the world had filled; rule 9 handed it back | shows own + world points, and its + arrow is gone where own + world = 10. It still WRITES own points only. Rule 9 stays as the net under it |
| The implant clinic (rule 12) | refused a stat that is 10 from the player's own points, so that implant's point could never be had | the 10 in the clinic's 14 dialogue conditions becomes 11 in memory after the data is loaded: the clinic sells, rule 9 frees one of the player's own points |

**How the two screens are done:** both of the game's layout files already give every row an "extra value" and a
"highest value" that the game obeys when it decides which arrow shows. Nothing of the layout files is changed; the
add-on writes those two numbers when the game fills the row in. A click on the + arrow is checked once more in code,
so a changed layout file cannot let a point through.

**Decided (Tefa 2026-12-22 evening, asked whether to keep it: *"11 yes"*):** skill points that find no room are
carried to the next level-up (not lost, not banked on a skill of the game's choosing).

**Known rough edges:** on the SPECIAL screen a point put into a stat that then reads 1 cannot be taken back with the
- arrow (the layout's own "lowest value" is 1); Reset on that screen still works. A perk's skill bonus previewed on
the level-up screen is cut at the ceiling in the preview (the game's own use of "highest value").

**Not looked at:** where the clinic limits the NUMBER of implants (by Endurance): with own Endurance 0 it may sell
none. Not found in the scripts by name; to read before the clinic is tested.

**The next desk start has to show**, beside section 14's six lines: the note's section 5 (the level-up rows' highest
values, a refused +, the carried points, the SPECIAL rows with the world's points, the 14 clinic conditions changed).

## 16. The third build's desk start, 2026-12-22 evening: two faults fixed, the rest proven on the test save

The full account: `modding-notes/2026-12-22f-third-build-desk-start-own-points-are-the-base-value.md`.

- **"Own points" are the stat's BASE value** `[measured live, n=2]`: a bobblehead's point sits inside the permanent
  value (base 5 + bobblehead = permanent 6). Sections 14 and 15 read "own" from the permanent value; with a bobblehead
  held rule 9 looped and the SPECIAL screen counted the point twice. Fixed in the add-on (`OwnInt`), installed.
  `[disproved 2026-12-22 evening]` section 14's "the game keeps a bobblehead's +1 in the same place as Nerd Rage's".
- **Rule 12 was off** (another add-on rewrites the form lookup we call; our strict check refused). Fixed: 14 of 14
  clinic lines, 14 conditions changed `[verified-live, n=1]`.
- Proven on the test save `[verified-live, n=1 each]`: the Raider's Guns 34 (F-513 fixed), a bobblehead counted, the
  overflow frees a point and the screen shows own + world with no + arrow at 10, a force-closed screen comes again,
  the level-up row's ceiling and no + arrow there, 0 handed out and 6 carried at all stats 0, 12 at the next level-up.
- **Not seen yet:** a new character (skills 0, the screen's 0 for F-512), the birth scene, the clinic's dialogue, a
  point placed on the SPECIAL screen in a stat that holds a world point.
- **The clinic's number of implants:** no limit by Endurance in this list (YUP TTW's greeting has no script);
  `engine-research/2026-12-22-reader/2026-12-22-reader-clinic-implant-count.md`. Whether to add one is Tefa's choice.

## 17. Armor is extra health: BUILT 2026-12-23, no game started (`[compile-verified]`, `[inferred-static]`) (FO-031)

Rule 13 of the add-on, in its own source file `core-rules/ngo_armor_pool.cpp` (the main file stays under the size
budget; `ngo_shared.h` is what the two share). Installed in the test profile's mod folder; the file it replaced is
kept beside the build (`core-rules/out/ngo_core_rules.installed-2026-12-22-1946.dll`, on this PC only).

**What changed against section 3's plan:** in this list the hit maths is NOT the game's own. JIP LN's option
`bIgnoreDTDRFix` is on (`JIP LN Settings INI`), so JIP's function `CalculateHitDamageHook` works out every hit
`[measured: the ini; JIP's public source read 2026-12-23]`. `[disproved 2026-12-23]` the reader note's "make DR and DT
read 0 at 0x009B5B33 and 0x009B5C85": those two reads are in the game's function, which never runs here.

**Part (a): armor values reduce nothing.** Damage Resistance (actor value 18) and Damage Threshold (76) read 0 for
every actor. Done where a value is READ: the "current value" functions (slots 2 and 3) in the function tables of the
actor-value part of the four actor classes (`tools/core_rules/reader/av_tables.py` prints them from the program file:
actor 0x0108418C, character 0x010869A4, creature 0x01086FE4, player 0x0108A974). JIP's maths and the game's both read
the two values through these, so one change serves both. All eight slots must hold the game's own functions or
nothing is written. Step order: 1 the value is read (ours) -> 2 the hit maths -> 3 the hit is applied.
What is NOT switched off: blocking (it adds to the threshold inside the hit maths) and perks that change the
threshold through the perk entry points.

**Part (b): the pool.** At the health call inside `Actor::HitMe` (0x0089B287, 8 bytes become a call to ours):
the worn piece is picked the game's way (head hit: the helmet; any other: the body armor), its condition is read,
the actor's own "wear this piece" is asked to take the damage off it (so the "badly damaged" message, the perks on
wear and god mode stay the game's), the condition is read again. If the piece went down, that much of the hit is
stopped; the rest goes to health. The hit record's wear field is zeroed, so the game's (here: JIP's) own wear step
later in the same hit does nothing. Step order: 1 hit maths -> 2 TTWVR's HitMe hook -> 3 HitMe up to the health call
-> 4 OURS -> 5 health taken -> 6 the old wear step (now idle).

**The numbers built (proposals, named in the file's settings table; Tefa sets them):**

| Name | Value | Meaning |
| --- | --- | --- |
| `POOL_PER_CONDITION` | 1.0 | health damage one condition point stops |
| `HEAD_HITS_USE_HELMET` | yes | a head hit eats the helmet; no helmet: straight to health |
| `POOL_SCALED_BY_DIFFICULTY` | yes | the pool takes the damage as the difficulty setting scales it, like health |

**Known limits, to see in the game:** a hit of less than one point may not move the piece and then passes to health;
an enemy's armor does NOT start full, as this said until 2026-12-27: 15 to 65 % seen live (section 26, finding 2); a
load refills the creatures' pools; falls, poison, radiation, chems and scripts do not pass through a hit and still
take health directly; in god mode the player's piece does not wear, so nothing is stopped (the log says so).

**The log proves it** (`ngo_core_rules.log`): at load `lever 13: on (...; DR and DT read 0 for everyone)`; at the
first hit which hit maths is at work; then for each of the first 300 hits after a load:
`lever 13: hit on <who>, body part N: damage X (x difficulty) -> body armor A -> B, health takes Y`.

**The desk test (one start, the test save):** 1 the load line; 2 `player.getav damagethreshold` reads 0 with armor
on; 3 god mode OFF, let one weak enemy hit the player: the armor's condition falls by the hit, health does not move;
4 shoot an armored enemy: its line shows the pool, it dies later than before; 5 shoot a creature with DT (a
radscorpion): its line says "nothing worn there" and the whole hit goes to health (the creatures' own pool was taken
out on 2026-12-23, section 18); 6 strip the armor: hits go straight to health.

## 18. Tefa's answers on the armor numbers, 2026-12-23 (word for word), and what they change (FO-031, FO-046 to FO-049)

> 11 we'll have different max conditions for different armor. and fixing worn armor in the wastes needs a field
> repair kit, and adds the worn armor's remaining condition to the players armor. any armor can be used to repair any
> armor. enemies need to have body and head armor tracked, so if they get shot in the head, then their body armor is
> still usable for repairs. 12 helmets will be tough armor so headshots won't come easy 13 we beef creature stats up,
> robots even more - being nearly indestructable to normal weapons and need to be shot with energy weapons 14 yes, can
> only be fixed with power armor. no armor can unequip automatically when broken, just not pretect at all.

| What Tefa decided | What it means for the build | State | ID |
| --- | --- | --- | --- |
| Every armor has its own max condition | the pool's size is the armor record's condition number: a table of every armor and helmet with a new number, written by our plugin. One condition point keeps stopping one point of damage | BUILT and SWITCHED ON 2026-12-23, never started (sections 19, 20) | FO-046 |
| Helmets are tough, headshots do not come easy | helmets get big condition numbers in the same table; a head hit keeps eating the helmet first, as built | built with it, section 19 | FO-046 |
| Enemies have body and head armor tracked apart | already so as built: the two worn pieces are the game's own two items, each with its own condition, so a headshot leaves the body armor's condition alone and it is looted as it was | built, to see in the game | FO-031 |
| No armor unequips when broken; it just protects nothing | already so as built (the game takes only a broken WEAPON out of the hands) | built, to see in the game | FO-031 |
| Repair in the wastes needs a field repair kit; the donor armor's remaining condition is ADDED to the player's armor; any armor repairs any armor (⚠️ later the same day: a share of it, section 22) | a new item (the kit) and a new repair step in place of the game's own "same kind only, skill decides" repair: target condition + donor's remaining condition, up to the target's max; the donor is used up. DECIDED 2026-12-23: the kit is used up each time, and merchants still repair armor for caps | to design, then build | FO-047 |
| Creatures are beefed up; robots even more, nearly indestructible to normal weapons, to be shot with energy weapons | the "pool from a creature's own DT and DR" of the first build is NOT the way: taken out on 2026-12-23, before any start. Instead: creature health raised by our plugin; robots get a large resistance to everything that is not an energy weapon. How much: numbers to propose | BUILT and SWITCHED ON 2026-12-23, never started (sections 19, 20) | FO-048 |
| Power armor is treated like other armor, but can only be fixed with power armor (⚠️ replaced later the same day: only near a workbench, with parts or another suit, section 22) | one exception in FO-047's repair step: a power armor target takes only a power armor donor | to build with FO-047 | FO-049 |

## 19. Armor conditions, creatures and robots: BUILT 2026-12-23, SWITCHED ON the same day (section 20), no game started (`[compile-verified]`, `[verified-numerically 2026-12-23]`) (FO-046, FO-048)

The numbers for Tefa, in plain words: `toughness-proposal.md`; every armor and creature: `toughness-proposal-lists.md`.
Code: `core-rules/ngo_toughness.cpp`. Both rules hang on `ARMOR_CONDITION_ON` / `CREATURES_ON`, on since section 20.

**Changed against section 18's plan:** done in memory by the add-on, not by records in our plugin. Copying about 600
armors and hundreds of creatures into our plugin would freeze them as they are today and undo every later fix of
TTW or YUP; worked out in the game, the rule follows any update and any new mod by itself.

**Rule 14, armor conditions.** Once, after the data is loaded: every armor record is walked and its max condition is
written from its own DT and DR (the sums are in the proposal). Step order: records loaded -> OURS -> items are made ->
rule 13 takes hits off the condition. Offsets read out of the program `[measured 2026-12-23]`: the list of all records at
0x011C54C0 (+4 number of chains, +8 the chains; a link is next, id, record: 0x00853130), record type at +4 (armor =
0x18), condition part +0x68 (its value +0x6C: 0x004872E0), slots +0x74, power armor bit 0x20 at +0x78 (0x00480D10),
DR x 100 at +0x178, DT at +0x17C (0x004BE180).
Left alone: Pip-Boys, glasses and the like, and pieces with condition 0 (quest armor that is meant to be broken).

**Rule 15, creatures and robots.** In rule 13's own step, after the armor and before health is taken, what is left of
a hit on a creature is made smaller. It is not a bigger health number, so health bars, scripts and saves see
what they always saw. A robot is creature kind 6 (base record +0x12C, 0x0059F3A0); an energy weapon is a weapon whose
skill (+0x15C, 0x008D85E0) is 34, or an explosive whose damage is energy (section 20); the weapon is read from the hit record (+0x30), which explosions fill in too
(0x009B5770). A creature's own DT is read past rule 13's "reads 0" and makes it tougher instead.
Not covered: damage that comes without a hit (fire that keeps burning, poison, radiation, scripts, falls), and limbs.

**Found on the way** `[measured 2026-12-23]`: eleven armors and helmets have a condition of 99,915 to 100,000,000 (the
Anchorage simulation's, Raul's jumpsuit). With rule 13 on and rule 14 off, whoever wears one is as good as
unkillable: the player in the simulation, Raul always, and the player for good with the Winterized Combat Armor.
**So rule 13 should not go to the play profile without rule 14.**

**With rule 15 off, creatures are SOFTER than in the shipped game** (their DT reads 0 and their pool is out). It is on now.

**What still gives protection:** 14 perks act on the threshold through a perk step of their own (entry point 0x38) and
keep working: Toughness, Stonewall, Sub-Dermal Armor, Atomic! (half of it), Big Brained, Brainless, Bonds of Steel,
Camarader-E, Fight the Power!, Hit the Deck, In Shining Armor, Marked, Reinforced Spine, Spineless; Kamikaze takes some
away `[inferred-static]`. The full list: `python tools/core_rules/armor_value_givers.py`.

**Switching on** (DONE 2026-12-23, section 20; the same steps after any change of a number): `core-rules/build.bat`,
`core-rules/test/build_test.bat`, `python tools/core_rules/toughness_table.py test` (must say "different: 0"), then
`... page`, install. In the game: the load line `lever 14: 664 armors read, 604 got a new max condition, 11 of them were
unbreakable` (fewer than 500 read = the list of records was not walked right); at a hit on a creature the line ends
in `lever 15: creature` / `robot, normal weapon` / `robot, energy weapon`.

## 20. Rules 14 and 15 switched on, plasma grenades, 32 books for every skill: 2026-12-23, no game started (`[compile-verified]`, `[verified-numerically 2026-12-23]`) (FO-046, FO-048, FO-030)

Installed in the test profile only: add-on 7e9118ac1d82, plugin 7adb816bf1f1. What they replaced is in `core-rules/out/`.

**Plasma grenades count as energy weapons against robots.** Every weapon names the value that resists its damage (+0x16C in
memory, byte 120 of its data in the plugin files); the game's own hit maths asks the hit's weapon for it (0x009B6443 calls
0x009B6600) `[measured 2026-12-23]`. 60 there is energy resistance, 61 EMP. So the rule is: the Energy Weapons skill, or the
Explosives skill with 60. Of the 77 explosives in the list that is the plasma grenade, the plasma mine, the stun grenade (15
damage) and a leftover test item. Pulse grenades and mines say 61 and stay normal; frag, cryo, fire and nukes say something else or
nothing. The test runs seven kinds of hit now (84 shares), and was seen to fail with the plasma case taken out.

**32 books for every skill, on every route.** 16 records in our plugin (`tools/core_rules/books_even.py`), every one the last version
copied whole with only the item changed; no new object lies in the world. Tables: `engine-research/2026-12-22-reader/
2026-12-22-reader-skill-books-same-number-per-skill.md` has the why.

| Where | Was | Is |
| --- | --- | --- |
| Scavenger's footlocker in the barn | Sneak | Survival |
| Filing cabinet, Nuka-Cola plant | Sneak | Speech |
| Mailbox at the gas station; the driver's footlocker (wasteland camp 4) | as it was | + one Barter each |
| Springvale's mailbox; the footlocker in the Deathclaw Sanctuary | as it was | + one Melee Weapons each |
| Tenpenny suite, science theme | Science | Energy Weapons, as in the Megaton house |
| Tenpenny Tower during the ghouls' attack, two copies | Barter, Speech | a plain old book |
| Derek Pacion's pocket (a child who cannot be killed) | Melee Weapons | Taeles of Chivalrie (a magazine) |
| Ignacio Rivas, one HELIOS One ending | Science | Programmer's Digest (a magazine) |
| Honest Hearts workbench crates | sometimes books, by luck | never books |

Checked: `check_plugin.py` (each record against the last version, field by field, only the listed changes) and `count_books.py`
(reads our plugin back and counts all eight routes: either home, ghouls let in or not, HELIOS One either way): 32 everywhere. With the
plugin before this one the same counter gives the hand count of 2026-12-22 exactly (30 to 34).
**Not touched:** the overpass camp's two copies (Barter, Melee Weapons). They most likely never appear in TTW `[inferred-static]`; if they
do, those two skills stand at 33. One look in the game: is reference 0464B6 of Fallout3.esm (the trigger) switched off.

**The sum now:** 416 books x 2 = 832, bobbleheads 120, Covert Ops 9, Survival Guru 12, the Speech talk 10 = 983 of 1,300. Left 317
for 49 level-ups: 6 each is 294, **23 short**. Proposal: 6 and 7 points in turn (318, one to spare). Tefa decides; it moves again
if bobbleheads become perks (FO-039).

**In the game** (the one desk start): the load line of rule 14 (section 19); a plasma grenade on a robot: the hit's line ends in
`robot, energy weapon`, a frag grenade's in `robot, normal weapon`; the gas station's mailbox holds two skill books.

## 21. Every perk against the start from 0, and rule 16: 2026-12-23, no game started (`[compile-verified]`, `[inferred-static]`) (FO-029, FO-030, FO-035, FO-038, FO-040)

Installed in the test profile only: add-on 5ef1d1969b26 (the plugin is unchanged, 7adb816bf1f1). The add-on it replaced is
`core-rules/out/ngo_core_rules.installed-2026-12-23-1100-before-rule-16.dll`. The proposal that came out of the same reading:
`traits-and-kit-proposal.md`.

**The numbers** `[measured 2026-12-23]` from the installed files: 16 traits (two may be taken), 146 perks left on the list, a perk at **every**
level (`iLevelsPerPerk` 1), so 49 picks (outside Hardcore; in Hardcore every second level, 25 picks: section 26, finding 3, 2026-12-27). `tools/core_rules/perk_reach.py`: what each needs, what each does, `pick` = the count below.

**All 146 can be reached** by level-up points alone `[verified-numerically 2026-12-23]`; 47 of them later than the level they are listed for, 11 by more than five levels.

**The level-up screen could trap the player** `[inferred-static 2026-12-23]`. Its perk page wants as many picks as there are, "Done" is dead until
then (`menus/levelup_menu.xml`: picked = wanted), a greyed perk cannot be clicked (0x00785AA0), and the list shows greyed perks
(`bHideUnavailablePerks=0` in both profiles). Few perks ask for nothing: at level 5 there are three and all are taken by then. So a character
with no stat at 4 yet, or whose first 4 is in Agility, Perception or Luck, has nothing to take at **level 5** and no way out. Strength or
Charisma first: never. After level 5: never, in any of the ten ways counted.

**Rule 16** (`core-rules/ngo_perk_page.cpp`): in front of the one call that goes from the skills to the perks (0x00785CF6 -> 0x00785830), it asks the
game's own question ("requirements met and level high enough", the one the greying uses, 0x00785150) for every perk shown. None: the picks go to 0 and
Done is alive, the greyed list stays to look at. Asked again at every Continue, because skill points just placed can bring a perk into reach; then the
pick comes back. Setting the ini switch to 1 would also have done it, but then no perk ahead is ever shown.
Tested outside the game with the shipped file: 9 of 9 cases (`core-rules/test/perk_page_test.cpp`). **The pick of such a level is lost** (list line 22).

**In the game** (part of the one desk start): the load line `lever 16: on (a level-up with no perk in reach can be left)`. New character, one point
in each stat, no stat at 4, up to level 5: `lever 16: level 5: none of the N perks shown can be taken: Done is open without a pick`, and Done
closes the screen. If Done stays dead although the line is there, the screen reads its number somewhere else than 0x60: look at the page switch, not at the count.

**Perks that give skill points for a while** `[hypothesis]`: Impartial Mediation and Broad Daylight are abilities, and lasting abilities sit in the value rule 6
reads (seen with a bobblehead, section 16). At the ceiling rule 6 would then bank as many of the player's own points and give them back when the ability goes: nothing
is lost, the perk does nothing there, and a message comes each time. One look: Sneak at its ceiling, light on, crouch, read the log's `lever 6` lines.
Perks that raise a SPECIAL stat for a while (Night Person, Walker Instinct, Solar Powered) do not move a ceiling: it counts own and named world points only.

**The skill sum of 983 stands** (section 20): none of the perks that sound like it (Gun Nut, Little Leaguer, Thief, Scoundrel, Daddy's Boy and Girl) gives skill
points in this list. In My Footsteps gives 10 Sneak only while its companion is there.

## 22. The field repair kit: how the game's repair screen works (read 2026-12-23, for FO-047 and FO-049; nothing built)

**The design that follows from this section is `docs/repair-kit-design.md` (2026-12-25; nothing built).**

From /gr's reading of the public rebuilt source, `external-research/topics/2026-12-23-how-the-repair-screen-picks-donors-and-works-out-the-result.md`
(each step explained there). All seven addresses begin a function in our own program too, and the calls between them are as described `[measured 2026-12-23]`:

| Step | Function | Called from |
| --- | --- | --- |
| may it be repaired | 0x00781860 | 0x00781783 |
| the screen opens | 0x007B7020 | 0x007803AA, 0x007B5D1C |
| who may be a donor (one "repair item group" call) | 0x007B6AA0 | 0x007B72F0 |
| a row's preview | 0x007B57F0 | through the list |
| **the formula** | 0x00648090 | **0x007B5901 (the preview) and 0x007B5DE2 (the repair), nobody else** |
| the click, the donor goes | 0x007B5B40 | through the menu |
| the repair | 0x007B5D80 | 0x007B5C45 |

So merchants do not use this formula: changing it leaves them alone `[inferred-static]`. Weapons do use this screen: the rule has to ask for the
item's type first. A road with less code: one shared repair list for every armor, power armor with its own `[hypothesis]`: the list's size limit is not checked.
**DECIDED 2026-12-23, the later and closer word (it replaces the same day's "all of what is left, in points"):**

> fallout, add in %, so light armor adds 25% of the points that the armor being used to repair player armor  has remaining. medium adds 50 and
> heavy armor adds 75% to the player armor

New condition = the player's armor + share x the points the donor has left, never above its own full condition. The share goes by the DONOR's class:

| Donor (used up) | Share | 200 points left in it give |
| --- | --- | --- |
| light | 25 % | 50 |
| medium | 50 % | 100 |
| heavy | 75 % | 150 |

Any armor repairs any armor, the kit is used up too, merchants still repair for caps. For the design: which share helmets and clothing without a class get, and
where the class sits in the armor record (neither looked up yet).

**POWER ARMOR (FO-049) is never repaired in the field, only near a workbench** (Tefa, the same day):

> actually power armor cannot be repaired on the field, only in designated places

> near a workbench, requires scrap metal, scrap electronics, fission battery OR other power armor - but enclave power armor and brotherhood power
> armor cannot be combined

> 1 no 2 agreed, but one set of parts is 3 of each scrap and 1 battery 3 agreed 4 no

- The field repair kit refuses it. At the workbench it takes EITHER parts OR another power armor, which is used up.
- One set of parts = 3 scrap metal + 3 scrap electronics + 1 fission battery = 25 % of the suit's FULL condition. Another suit = 75 % of the points it has left.
- An Enclave and a Brotherhood suit never repair each other; a suit that is neither takes parts or its own kind.
- Merchants do not repair power armor (their repair does not use the formula above: a piece of work of its own). Worn-out power armor is not used up to
  repair ordinary armor.
- Still to do for the design: a list of every power armor in the load order, sorted by side, for Tefa to look over.

**Two small points left for the design** (from the research hand-off of 2026-12-23, folded in here): a set of parts never lifts a suit above its own
full condition, and a set used on a suit missing less than 25 % is used up whole `[hypothesis]` (the plain reading, not said by Tefa); whether power
armor HELMETS follow the same rule is still open. Before the repair kit is built, know that most ordinary helmets are never found by a head hit
(deep check DC-001).

## 23. Tefa's answers, 2026-12-23 early afternoon (word for word), and what they decide

> yes to all

Asked were eleven numbered questions (10 to 20), with "'Yes to all' means my advice on 10 to 19" above them. So:

| Asked | Decided | ID |
| --- | --- | --- |
| 10 the eight traits | as in the table, `traits-and-kit-proposal.md` part 1 | FO-029 |
| 11 Logan's Loophole | off the list | FO-029 |
| 12 Educated | 1 extra skill point at every level-up until 23 are given; level-ups stay at 6 for everybody | FO-040, FO-030 |
| 13 Tag! | off the list | FO-038 |
| 14 the starter kit | 5 stimpaks, 30 rounds 10mm, 5 lockpicks, 3 purified water, 50 caps; 1 field repair kit once it exists | FO-035 |
| 15 the four bonus packs | gone | FO-035 |
| 16 a perk pick with nothing to take | waits for the next level-up | FO-050 |
| 17 the repair kit | adds a share of the points the donor has left, by its class: 25 / 50 / 75 % (the later word of the same day, section 22) | FO-047 |
| 18 chems, drinks, perks and rewards that protected | one rule: each hit smaller, before the armor | FO-031 |
| 19 their numbers | as in the first table of `chems-proposal.md`, the two brakes included | FO-031 |

**The skill sum is closed with this:** 983 from the world + 294 from 49 level-ups + 23 from Educated = **1,300 exactly**. It moves again only
if bobbleheads become perks (FO-039). Built the same afternoon, all but the repair kit: section 24.

## 24. The four batches of 2026-12-23 afternoon: traits, Educated and waiting picks, the starter kit, the chems (no game started)

What the game does today in each of these places: `modding-notes/2026-12-23e-traits-educated-kit-chems-what-the-game-does.md`. Everything
here is `[compile-verified]` or `[inferred-static]` until its look in the game.

### Batch 1: the traits, two perks and the packs (plugin only; FO-029, FO-035, FO-038, FO-040)

- **The eight traits** do what the table in `traits-and-kit-proposal.md` part 1 says, with new texts and without anything asked first (Four Eyes
  wanted Perception 2 or more). Built from steps other perks of this list use (`tools/core_rules/traits.py`); Hoarder's +25 is an ability of our own.
- **Logan's Loophole and Tag! are off the list**, the trait screen included: it leaves out what cannot be taken, like the perk list.
- **"Any type of glasses" means 38 things** (our own list `NGOGlassesList`): everything that asked for Four Eyes until now, goggled helmets
  too (Legion, NCR, raider), and the two night vision goggles.
- **The glasses gave Perception to whoever has Four Eyes** (+2, Lucky Shades +3). That is gone: nine effects, one number each. The one hat that
  gave +1 to everybody else now gives it to everybody.
- **The four bonus packs' menu no longer starts with the game.** A save where it already runs keeps it: seen only from a new game.
- **Educated** has its new text; what it does is batch 2.
- One side effect, small: the perk Here and Now ("a level at once") hands out the missing experience, so an Early Bird who takes it at
  night comes out a tenth short, and one who takes it in the morning a little over.

Checked: `check_plugin.py` reads all 46 records back and `check_traits.py` puts each trait's steps into words and compares them with the decided
table, written down there a second time. `mutate_plugin.py` plants thirteen mistakes, one byte each: all caught.
`count_books.py`: still 32 of every book.

**In the game** (new character): the trait screen has 15 traits, no Logan's Loophole; each of the eight shows its new text; `player.hasperk`
for one of them and the Pip-Boy's effects show no SPECIAL change; after Vault 101 no pack menu comes.

### Batch 2: Educated, and a perk pick that waits (add-on only; FO-040, FO-050)

- **Rule 18, Educated:** 1 skill point more at every level-up (7 instead of 6) until 23 are given, counted in the save. Taken at level 4 it is done
  at level 27. It goes in before the room under the ceilings is looked at, so a point without room is carried like the others.
- **Rule 17, the waiting pick:** a perk pick that finds nothing in reach is kept in the save and offered at the next level-up, on top of that
  level's own. The page then says 2 picks (or more), never more than there are perks in reach; what is left waits on. A message says so.
- **Two picks in one level-up needed one more change:** the game's click takes the mark off every other perk first. Ours leaves the marks while
  there is room; with all picks used, a new click takes the place of one. With one pick it is the game's own click.
- At level 50 there is no later screen: a pick left over there is lost, and the message says that.
- Saves from before today still load: what they do not have yet counts as nothing given, nothing waiting.

Checked: `perk_page_test.cpp` runs the shipped file against made-up screens (34 cases); `mutate_addon.py` (new) builds the add-on's rules with one mistake each
and wants the test to fail: 11 of 11 caught. `check_addon_sites.py`: 84 spots in the game's program are what the add-on expects.

**In the game** (`ngo_core_rules.log`): `lever 17: on (... several can be used in one level-up)`; with the points spread at level 5 `picks: 1 on the page + 0
waiting -> 0 now, 1 wait`, Done closes the screen and the message comes; at level 6 `1 + 1 -> 2 now`: two perks can be marked, Done, both
are in the Pip-Boy; with `player.addperk 31DD8` the next level-up shows 7 points and `Educated: +1 skill point (1 of 23 given)`; save, load, the numbers are back.

### Batch 3: the starter kit (add-on only; FO-035)

- **Rule 19:** when the quest "Escape!" (CG04) is completed, about 15 seconds after the vault's exit door, and no menu is open (a level-up screen
  goes first), the kit goes in: 5 stimpaks, 3 purified water, 30 rounds for the 10mm pistol, 5 bobby pins (the lockpicks), 50 caps. One message
  for all of it. That it was given is in the save, so it comes once.
- **Only on leaving Vault 101.** Whoever starts in Goodsprings has Doc Mitchell's bag.
- **An old save** that had already left the vault gets nothing; one that is still inside gets the kit when it leaves.
- The field repair kit (FO-047) is one line in the table at the top of `ngo_starter_kit.cpp` once it exists.

Checked: `starter_kit_test.cpp` runs the shipped file through made-up starts; `mutate_addon.py` plants nine mistakes in it, all caught; the five things
and the quest are compared with the records of the list (`check_world_sources.py`).

**In the game:** `lever 19: on (the kit comes when "Escape!" is completed)`; after the vault door five lines `starter kit: 5 stimpaks: he had A, has A+5`,
then `5 of 5 things arrived` and the message. Quick way without the birth scenes: a save inside the vault, then `SetStage CG04 200`.

### Batch 4: chems, drinks, perks and rewards that protect (add-on + one record; FO-031)

- **Rule 20:** resistance takes that many per cent off every hit, threshold that many points, **before** the armor gets its turn. All per cents
  together take at most half; at least a fifth of a hit always gets through. The numbers are the table in `chems-proposal.md`.
- **For people only** (you, companions, enemies). Creatures and robots keep their own rule.
- **It reads the effects running on the person**, not the game's own total, which holds the worn armor's share too. So the companions' third
  (Companion Suite), Superior Defender, Survival Guru, Barkskin and the like work again by themselves, and a chem of a new mod will too.
  What a worn thing's enchantment gives is not counted, and what takes protection away can use up a chem but never makes a hit bigger.
- **Datura Hide** protects 3 points for 2 minutes instead of 1 point for 1 minute (`chems.py`).
- It is only on while armor values read 0 for everybody (rule 13); otherwise the game would count a chem a second time.
- Falls, poison, radiation and damage to a limb do not go through here, as with the armor.

Checked: `chems_test.cpp` runs the shipped file against the decided table and 13 odd cases; `mutate_addon.py` plants twelve mistakes in it, all caught (32 of 32 over
all three files); the plugin's own planted mistakes 16 of 16; `check_addon_sites.py` now asks about every place the rule reads.

**In the game:** `lever 20: on (...)`; a hit with nothing taken has no `lever 20` in its line; after a Med-X the same enemy's hits read `lever 20: 25 % and 0
point(s) of protection: A -> 0.75 A`, and the armor goes down by the smaller number; with Battle Brew on top 60 % is named and half is taken.

## 25. Armor protects limbs too: DECIDED 2026-12-23, nothing built (FO-053, deep check DC-003)

Asked: "should armor also protect arms, legs and head from being crippled? My advice is yes, by the same share of the hit that the armor stops." Tefa: *"yes"*.

- The armor stops the whole hit: the limb takes nothing. It stops half: the limb takes half. Broken or no armor: the limb takes all of it.
- Whichever piece took the hit counts: the helmet for the head, the body armor for everything else.
- Robots and creatures wear nothing, so nothing changes for them (`toughness-proposal.md`: a robot's legs can still be shot out).
- Not asked, so not decided: whether a chem's protection (rule 20) should also spare the limb. Left out of the build unless Tefa says so.

**Where, for the build** `[measured 2026-12-23, the program file]`: the limb number sits in the hit record at +0x20 (stored at 0x009B6F4D) and `HitMe` reads it at
0x0089BD34, after the health call our step stands in, so our step can still make it smaller. Order: hit maths -> limb number -> OURS -> health -> limb. Two traps:
1. A shot at the weapon in somebody's hand (body part 14) reads the same number (0x0089BBED): leave it alone there.
2. An explosion does not use it: it spreads the whole hit over the limbs from `HitMe`'s own copy (0x0089BB06, `[ebp-0x68]`), and that copy is read again further down
   (0x0089C455 and later). What those later reads are for has to be read before anything is changed there.

This replaces "damage to a limb does not go through here" in sections 19 and 24 as soon as it is built. `[inferred-static]`, no game started.

## 26. The desk start of rules 13 to 20, 2026-12-27 evening (one start, simulator, test profile and test save): what is proven, what is not (FO-029, FO-030, FO-031, FO-035, FO-046, FO-048, FO-050, FO-051, FO-052)

Started 20:49 with the add-on f701ca5f3558 and the plugin 8456f8d6d85c. No crash. Everything below is `[verified-live 2026-12-27, n=1]` unless it says otherwise.
"n=1" means one start on one save; the hit lines themselves were seen many times.

**Works as decided:**

| Rule | What was seen |
| --- | --- |
| 1 to 20 | every load line is there: `664 armors read, 604 got a new max condition, 11 unbreakable`; the player's DR and DT read 0 |
| 13, armor first | a Bark Scorpion on the player: damage 50, body armor 52.5 -> 7.5, health takes 0; the next 25: armor 7.5 -> 0, health takes 17.48; broken armor: health takes all |
| 13, the wear perk | 45 points of wear stopped a hit of 50: the piece can take the hit, so it is stopped whole (written so in the code, not a fault) |
| 13, the helmet | a power armor helmet in a head hit: 50.0 -> 18.4, nothing to health |
| 15, robots | energy weapon on a Protectron 19.70 -> 14.07 (x 1/1.4); a 10mm pistol 12.99 -> 0.93 (x 1/14), about 46 hits to break it; frag grenade 89.40 -> 6.39 (`normal weapon`); plasma grenade 156.50 -> 111.79 (`energy weapon`) |
| 15, creatures | giant radscorpion 4.51 -> 1.88 |
| 20, Med-X | `25 % and 0 point(s) of protection: 16.18 -> 12.13`, and the armor wears by the smaller number |
| 19, starter kit | 5 stimpaks, 3 purified water, 30 rounds, 5 bobby pins, 50 caps: 5 of 5 given (seen through fault F-548 below, not yet on a new character) |
| 2 and 18, Educated | 6 + 1 = 7 points per level-up, counted "1 of 23" and up |
| 6 and 10, the ceiling | with every stat at 1, all 13 skills are held at 10 and the rest is banked; no room at all: 0 handed out, 7 and then 14 carried on |
| 5 and 11, SPECIAL | 1 point per level-up on its own screen, seven placed one by one |
| 16 and 17, the perk page | every stat at 1 and every perk in reach already taken, level 8: `0 of 131 perks shown can be taken ... 0 now, 1 wait: Done is open without a pick`, Done closes the page with a message; level 10: "CHOOSE 2 PERKS", two marked, both given (F-528). Its list is the one the page opened with: a perk given by console while it is open still counts as free |
| 9, a stat at 10 | a point forced into a full Luck by the test tool (a player has no arrow there): `own 11: own -> 10, 1 free point(s) wait now`, the screen comes back |
| 5, a screen shut without Done | `0 of 1 point(s) placed, 1 still wait`; the screen comes back after half a minute (section 13, thing 3: settled) |
| 6, an ability that comes and goes | Sneak at its ceiling, a lasting +5 taken away: `Sneak 5 ... moved +5 -> 10, bank 0`; given back: `moved -5, bank 5`. So Broad Daylight and Impartial Mediation will do the same (section 21's guess), one message each time. The Pip-Boy light itself was not switched |
| 32 books | the gas station's mailbox: Junktown Jerky Vendor + Guns and Bullets; Springvale's: Grognak + Pugilism Illustrated (copies placed from the same records). The camp's trigger 0464B6 is disabled, so its two books never appear: 32 stands |

**Two faults proven, so their fixes may be built now:** F-547 / DC-001 (a Talon Combat Helmet worn, five head hits, `nothing worn there`, all to health) and
F-548 / DC-002 (a copy of the test save without its `.nvse` file: the whole kit and a SPECIAL point a second time).

**Four new findings:**

1. **Titans of The New West puts its own numbers over rule 14 for power armor.** Live after a load: Enclave Power Armor Mk II max condition 1000, DR 28, DT 32
   (rule 14 gives 1060 from TTW's DR 40 / DT 20); its helmet 125 where rule 14 gives 690, so power armor helmets are about five times weaker than decided. Cause:
   `config/TNW_Armors/*.ini` (57 files, `DR=`, `DT=`, `CN=`) and the switch `[Stats] bImprovedCN = 1` in `config/TNW_Titans.ini` (our bridge mod "Titans settings for VR").
   **Fixed the same evening (F-721):** our core rules mod brings its own copy of that settings file with `bImprovedCN = 0` (`install_test.py` makes it fresh from the bridge mod's at every install), so the
   switch is off only where the core rules are ticked; the mod has to stand above the bridge mod. Second start, after a load: 1060 and 690, 880 and 590, 960 and 640, all as decided. DR and DT are still
   Titans', which does not matter: rule 13 reads them as 0.
2. **Enemies' armor does not start full** (section 17 said so, corrected there). Talon Combat Armor, max 340: 51, 72, 85, 153, 221, so 15 to 65 %. Enclave body armor 300 to 500
   of 1000, helmets 50 and 62.5 of 125, raiders 31 to 37. Enemies are therefore softer than the toughness proposal reckoned. A question for Tefa.
3. **In Hardcore mode a perk comes every second level, not every level.** TTW's own file says 1 (`iLevelsPerPerk`), but its script `TTWHardcoreFunctionScript` sets it to its global
   `TTWHardcoreLevelsPerPerk`; the test save reads 2 live. So 25 picks up to level 50 where section 21 counts 49. Outside Hardcore 49 stands `[inferred-static]`. The SPECIAL point and the
   skill points come every level all the same. A question for Tefa.
4. **Nothing the add-on remembers per save was ever saved (F-720), and never had been since the first build.** xNVSE writes the record only of an add-on that asked for a number of its own
   (`SetOpcodeBase`) while loading; ours did not, so every save got `HandleSaveGame: plugin NeverGetsOldCoreRules has the default opcode base registered for serialization` in `nvse.log`
   and every load `state: this save has no record of ours`. In play: the skill bank, carried skill points, waiting SPECIAL points and perk picks gone at every load, and Educated counting its 23
   from the start again. Fixed the same evening: number 3F20, `tools/core_rules/check_save_record.py` (red on the old file, green on the new one; it also compares with every other add-on installed).
   Second start (21:22): `state: saved with the game`, the chunk 3F20 is in the `.nvse` file, after the load `loaded (record version 3) ... 1 point(s) waiting, start points 1 ... Educated gave 1`.

`lever 14: ... 237 not understood` in the log is not a fault: they are the 237 armor add-on pieces of the load order (ARMA records, counted in the files), which have no condition.

**Not looked at in these two starts:** the new character (birth scenes, traits, the kit at the vault door), an armor's wear over a long fight, the headset itself.
