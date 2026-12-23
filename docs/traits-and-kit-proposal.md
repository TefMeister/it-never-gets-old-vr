# The traits, Educated, Tag! and the starter kit: the proposal (FO-029, FO-035, FO-038, FO-040)

**DECIDED 2026-12-23 (Tefa: *"yes to all"*): on every question below, the way marked "my advice" (questions 1 and 5: as listed). BUILT
the same day** (`core-rules.md` section 24, batches 1 to 3), never started in the game; only the field repair kit in part 4 is still to come. The other ways stay on the page only as the record of what was weighed. Already decided on 2026-12-22: the eight
traits that move points are changed, not removed; no tag skills; one fixed kit for everyone; Educated gets a new effect.
This page only says *what*. Every effect below uses a step that perks in this list already use, so each one can be built
`[inferred-static 2026-12-23]` (`python tools/core_rules/perk_reach.py effects`). The numbers are starting points.

## 1. The eight traits

You may take two. Each keeps its idea, gives something, costs something, and moves no SPECIAL or skill point any more.

| Trait | Today | Proposed: good | Proposed: bad |
| --- | --- | --- | --- |
| Small Frame | +1 Agility, limbs cripple 25 % easier | you run 10 % faster | limbs cripple 25 % easier (as now) |
| Four Eyes | Perception up with glasses, down without | with glasses on, your shots spread 10 % less | without glasses, 10 % more |
| Good Natured | +5 on five skills, -5 on five others | everything you buy costs 10 % less | you do 5 % less damage |
| Skilled | +5 on every skill, 10 % less experience | you reload 15 % faster | 10 % less experience (as now) |
| Claustrophobia | all stats +1 outside, -1 inside | outside you do 10 % more damage | inside 10 % less |
| Early Bird | all stats +2 in the morning, -1 at night | 6 to 12: 20 % more experience | 18 to 6: 10 % less |
| Hoarder | +25 to carry, all stats -1 while carrying under 160 | +25 to carry (as now) | carrying under 100: 10 % less damage |
| Hot Blooded | under half health: 15 % more damage, Agility and Perception -2 | under half health: 15 % more damage (as now) | under half health: shots spread 20 % more |

Two of them do not even fit a start from 0 as they are: Four Eyes asks for Perception 2 or more, so nobody could take it at
birth, and Hoarder's 160 is nearly all you can carry with Strength 0 (150, 175 with the trait).

**One more, found on the way: Logan's Loophole.** It stops experience, perks and points at level 30 for good. With our rules that is
20 SPECIAL points and 120 skill points gone, so whoever picks it can never max out. My advice: off the list. The other way:
it stays, as the player's own choice. The remaining seven traits (Built to Destroy, Fast Shot, Heavy Handed, Kamikaze, Loose
Cannon, Trigger Discipline, Wild Wasteland) move no points and stay as they are.

## 2. Educated: it hands out the 23 missing skill points

Today it does nothing (skill points are a fixed 6 per level-up). And 23 skill points are still missing before every skill can reach
100 (`core-rules.md` section 20). My advice is to let one solve the other:

**With Educated you get 1 extra skill point at every level-up, until it has given 23.**

- It is needed to max out, just like Comprehension: a perk you have to find room for, which is your idea of maxing out.
- It has to be taken at level 27 at the latest, or the last points are lost (level-ups 28 to 50 are exactly 23). The perk's text says so.
- It asks for Intelligence 4 and level 4, as now.

The other way: 6 and 7 points in turn for everybody (one point too many in the end), and Educated gets something else: 10 %
more experience.

## 3. Tag!

It only picked a fourth tag skill, and there are none. My advice: off the list. There are about 145 other perks for 49 picks.
The other way: one skill of your choice may stand 10 above its ceiling (never over 100). That is a new screen to build.

## 4. The starter kit

Given to everyone once, on leaving Vault 101, on top of what you found in there:

| | |
| --- | --- |
| 5 stimpaks | 3 purified water |
| 30 rounds for the 10mm pistol | 50 caps |
| 5 lockpicks | 1 field repair kit, once that exists (FO-047) |

You leave the vault with little: a jumpsuit worth 10 extra health, the BB gun, Amata's 10mm pistol with about 30 rounds, 10
lockpicks, and whatever you took from a guard (their armor is worth 95, the helmet 75). Doc Mitchell's bag stays as it is; without tag
skills he gives 4 stimpaks, 18 caps, 6 lockpicks and a 9mm pistol with 30 rounds.

**The four bonus packs would undo this.** Right after the vault a menu offers them, for free. With armor as extra health, on a body with 100:

| Pack | Armor, as extra health | What else |
| --- | --- | --- |
| Mercenary | **370** | grenade rifle with 20 grenades, 3 doctor's bags, 3 super stimpaks |
| Caravan | 170 | shotgun with 40 shells, 4 weapon repair kits, binoculars |
| Classic | 170 | 10mm pistol with 50 rounds, 5 stimpaks, canteen |
| Tribal | 110 | 10 throwing spears, machete, 5 poisons |

My advice: the menu does not appear any more. The other way: it stays, off until the player says yes, as now.

## 5. Every perk against a start from 0

All 146 perks that are left can be reached `[verified-numerically 2026-12-23]`; none asks for more than a character can have. 47 of them come later than
the level the game lists them for, 11 by more than five levels (In Shining Armor: listed 2, level 16 at the earliest; Mad Bomber
6 and 16; Rad Child 4 and 13; Ninja 20 and 28). That fits your idea, so I would leave them.
The whole table: `python tools/core_rules/perk_reach.py pick`.

**A real fault turned up, and it is fixed.** At level 5 a character who spreads points evenly, or starts with Agility, Perception or
Luck, has no perk to take. The level-up screen only lets you out after a pick, so you would have been stuck in it.
Rule 16 in our add-on opens the way out when nothing can be picked. Built, tested outside the game, in the test setup, never seen running.
That level's pick is lost at the moment. My advice: it waits for the next level-up, like skill points without room do.

## The questions

1. The eight traits as in the table? Name the ones you want different.
2. Logan's Loophole off the list (my advice), or the player's own choice?
3. Educated hands out the 23 missing points (my advice), or 6 and 7 in turn for everybody?
4. Tag! off the list (my advice), or 10 above the ceiling for one skill?
5. The starter kit as listed? Anything in or out?
6. The four bonus packs gone (my advice), or offered as now?
7. A perk pick that finds nothing waits for the next level-up (my advice), or is lost?

## How it would be built (for the session)

All in our plugin and add-on, for the core rules mod only.

- **Traits:** eight records copied whole, their ability lines out, perk steps in: run speed 42, limb damage 6, gun spread 34, buying price
  17, weapon damage 0, reload 37, experience 9, carry weight 22. Conditions that perks or abilities here already use: indoors (function 300),
  the hour (global `GameHour`), health share (431), carried weight (value 46), "wears one of this list" (182). Four Eyes needs one new list with the
  glasses, and the Perception lines out of the seven enchantments that ask for the trait. New texts for all eight.
- **Logan's Loophole, Tag!:** the "can be taken" byte, as with Intense Training (`build_plugin.py`, `PERK_NOT_TAKEABLE`).
- **Educated:** its perk step (10) is never asked any more, rule 2 stands in its place. Rule 2 asks "has the perk", adds 1 and counts to 23; the count
  goes into the save record (a new version of it; an old save starts counting at 0). Carried points as they are now.
- **Kit:** the add-on or a small quest script gives it once, when the vault door is behind the player; the once goes into the save record.
- **Packs:** the menu's quest (`TTWPreorderMenuQuest`) no longer starts by itself.
- **A waiting pick:** rule 16 writes it into the save record and puts it on the next screen. ❓ To see first: that the perk page takes two picks `[hypothesis]`.
