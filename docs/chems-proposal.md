# What do Med-X, whiskey and Nerd Rage do now? The proposal (FO-031)

**DECIDED 2026-12-23 (Tefa: *"yes to all"*): the one rule, taken off before the armor, with the numbers of the first table and the two
brakes. BUILT the same day** (rule 20, `core-rules.md` section 24), never started in the game. "The other way" below is only the record of what was weighed. Since armor became extra health, "protection" as a
number is gone, and nine things to eat and drink, Nerd Rage and a few rewards lost what they did with it.
The full list, read out of the installed files: `python tools/core_rules/armor_value_givers.py` `[measured 2026-12-23]`.

## My advice: one rule for all of them

**Worn armor is extra health. Protection from a chem, a drink, a perk or a reward makes every hit smaller.**

- "Resistance" (Med-X, Slasher, Battle Brew): that many per cent off every hit.
- "Threshold" (whiskey, tequila, Nerd Rage and so on): that many points off every hit.
- It comes off **before** the armor, so your armor lasts longer too. That way a dose is never wasted while the armor still holds,
  and it works the way Toughness and Stonewall already do.
- Two brakes: all the per cents together never take more than **half** of a hit, and a hit always does at least **a fifth** of
  itself (the game's own floor).

Why this one: the texts in the game stay true ("+15 Damage Threshold"), one rule covers the whole list, and a chem from a
new mod follows by itself. Enemies who take Med-X get the same.

| | In the game today (dead) | Proposed | A hit of 10 | of 30 | of 60 |
| --- | --- | --- | --- | --- | --- |
| Med-X | 25 % for 4 min | the same | 7.5 | 22.5 | 45 |
| Slasher | 25 % for 1 min, and more damage (that part still works) | the same | 7.5 | 22.5 | 45 |
| Battle Brew | 35 % for 4 min | the same | 6.5 | 19.5 | 39 |
| Med-X and Battle Brew together | 60 % | 50 % (the brake) | 5 | 15 | 30 |
| Whiskey and Irradiated Whiskey, only with the Whiskey Rose perk (or for Cass) | 2 points for 4 min | the same | 8 | 28 | 58 |
| Wasteland Tequila, also only with Whiskey Rose (or for Cass) | 2 points for 4 min | the same | 8 | 28 | 58 |
| Large Wasteland Tequila, the same | 3 points for 2 min | the same | 7 | 27 | 57 |
| Nuka-Cola Quartz | 2 points for 2 min | the same | 8 | 28 | 58 |
| Datura Hide | 1 point for 1 min | **3 points for 2 min** (1 is too little to notice) | 7 | 27 | 57 |
| Nerd Rage (health at a fifth or less) | 15 points | the same | 2 | 15 | 45 |

**What comes back by itself with the same rule:** the third off every hit that TTW's "Companion Suite" perk
means for your companions (whether it really reaches them is not checked), Superior Defender 10 % while standing still, Survival Guru 6 %, the Endurance bobblehead 5 %, Barkskin 5 %,
Big-Brained 5 %, Pitt Fighter 3 %, the other half of Atomic!, and what Charon and Butch bring.
Creatures and robots are left out: their toughness has its own rule (`toughness-proposal.md`).

## The other way: each gets something new

If a chem should feel different from armor altogether, these are the numbers I would start from:

| | Instead of protection |
| --- | --- |
| Med-X | 50 more health for 4 minutes |
| Slasher | keeps its extra damage, and you run 15 % faster for 1 minute |
| Battle Brew | nothing extra: it already heals 50 and gives 1 Strength |
| The whiskeys and tequilas | 1 health back every 4 seconds while they last |
| Nuka-Cola Quartz | nothing extra: it already heals and lets you see in the dark |
| Datura Hide | 25 poison resistance for 2 minutes |
| Nerd Rage | Strength 10 as now, and 25 % more damage |

The companions would then need a line of their own, and the texts in the game would be wrong until each is rewritten.

## The questions

1. The one rule (my advice), or something new for each?
2. If the one rule: off the hit before the armor (my advice), or only off what gets through to your body?
3. Are the numbers in the first table right, Nerd Rage's 15 and the two brakes included?

## How it would be built (for the session)

In rule 13's step (`core-rules/ngo_armor_pool.cpp`), in front of the armor, for people only. ❓ To read first: the add-on has to
tell a chem's share from the worn armor's. The game's own number for resistance and threshold holds both together `[hypothesis]`, so
the plan is to add up the actor's running effects that name value 18 or 76 instead; where the game keeps that list
is not looked up yet. No game needed until the desk test. Datura Hide's new number is one changed record in our plugin.
