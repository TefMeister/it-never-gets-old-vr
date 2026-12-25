# The field repair kit and power armor repair: the design (FO-047, FO-049)

2026-12-25, Build PC, Fable, /pd. **A design. Nothing built, the game not started.** Every address below was read today
in our own unpacked program with `tools/core_rules/exe.py dis` (the file on disk); the meaning of each function is
/gr's reading (`external-research/topics/2026-12-23-how-the-repair-screen-picks-donors-and-works-out-the-result.md`)
unless a tag says otherwise. What Tefa decided is in `core-rules.md` section 22 and is not repeated here.

## 1. What was read today `[inferred-static 2026-12-25, our program, n=1 read each]`

**The formula `0x00648090`** is called as `(Repair skill, target %, donor %, int* out)`, plain C calling, the result
on the float stack as a percent of the TARGET's full condition. Both callers divide it by 100, cap it at 1 (`0x0040EBD0`)
and multiply by the target's full condition.

| Call | Where | The broken item | The donor |
| --- | --- | --- | --- |
| the row's preview | `0x007B5901` | `*(0x011DA760)` | the caller's second argument, `[ebp+0x0C]` |
| the repair itself | `0x007B5DE2` | `*(0x011DA760)` | the caller's first argument, `[ebp+0x08]` |

At both calls `ebp` is still the caller's own frame, so a small stub put in place of the call can read the donor
without touching anything else. The preview passes the address of a local set to -1 as `out`; the repair passes 0.

**The donor goes** in the click step: `0x007B5C45` calls the repair, and `0x007B5C7B` (the player's function at
`+0x17C` of its table, on `*(0x011DEA3C)`) takes one of the donor away right after.

**"May it be repaired" (`0x00781860`) and the list of donors (`0x007B6AA0`)** both go `0x0096A2D0` ->
`0x004BF220` -> **`0x004D4BD0`** (at `0x007819A1` and `0x007B6B07`): the one place the game asks "which carried items
may repair this". What `0x004D4BD0` hands back (the shape of its list) was NOT read.

## 2. The design

### a. Who may be a donor: by the armor's own repair list, set by the add-on at load (no hook)

The game's rule is data: each armor names a repair list, and the list function offers carried items that are on it.
Rule 14 already walks every armor in the load order at load (`lever 14: 664 armors read`). In the same walk:

- build ONE list in memory holding every armor that is not power armor, and point every such armor's repair list at it;
- point every power armor's repair list at nothing.

So "any armor repairs any armor" is true for every armor of every mod in the list, with no plugin records to keep in
step and no hook into a list we have not read. Weapons are not touched. A list of several hundred forms: no limit is
known `[hypothesis]`; the first desk start shows it (the Repair button on a worn armor with another armor carried).

### b. No kit, no repair; power armor never in the field: one wrap around `0x00781860`

Our function in front of "may it be repaired": if the item is armor, then power armor -> no; no field repair kit
carried -> no; else the game's own answer. (A stack of two of the same power armor would otherwise still repair
itself: the game says yes to any stack without looking at the list.) Everything else goes to the game's own function
untouched.

### c. The number: a stub at each of the two formula calls

`NgoRepaired(skill, target %, donor %, out)`, reached from two stubs that also hand it the donor:

- the broken item is not armor -> the game's formula, same arguments (guns stay as they are);
- else: donor points = donor % x the donor's full condition; share by the DONOR's class: light 25 %, medium 50 %,
  heavy 75 %; result = (target points + share x donor points) / the target's full condition, as a percent, capped at
  100. Repair skill plays no part (Tefa's rule has none). `out` is left as the caller set it.

"Full condition" is what the game's own calls give (`0x004BCF00` on the item, as the caller uses), so rule 14's new
full conditions are the ones counted. The preview and the repair use the same function: what the row shows is what is
written.

**Light, medium, heavy:** the game knows only "heavy", "medium" and neither; neither IS light. So a helmet, a hat or
clothing with no class counts as light and gives 25 %. (This answers section 22's open point from the game's own data;
Tefa has not said it.)

### d. The kit is used up: a stub at `0x007B5C45`

After the game's repair call returns, if the broken item is armor: take one kit from the player, the way the game
takes the donor two lines later. Order matters: the kit goes only when a repair really ran.

### e. The kit itself (plugin)

One misc item, "Field Repair Kit", in `It Never Gets Old - Core Rules.esp`; one in the starter kit (rule 19, as decided).
Where else kits come from (merchants, loot, a recipe) is NOT decided: asked below.

### f. Power armor at a workbench (FO-049): its own step, after the kit works

The field side is done by b: the kit refuses it. The workbench side needs a way in, and none of the repair screen can
be reused as it is (the screen takes a donor ITEM; parts are three items and a count). Proposal, the smallest thing
that does what was decided:

- a line on the workbench's own menu, "Repair power armor", there only while a damaged power armor piece is worn or
  carried (the plugin's part: the workbench's activation script);
- it opens a message with up to two buttons: "Parts (3 scrap metal, 3 scrap electronics, 1 fission battery): +25 % of
  full" and "Another suit: <name>, +N points", each only when the player has it; Enclave and Brotherhood never offered
  for each other; suits of neither side: parts or the same kind;
- the add-on does the sum and writes the condition (the same writer as c), takes the parts or the donor suit.

Needs first, no game: the list of every power armor in the load order by side (Enclave / Brotherhood / neither), for
Tefa to look over (`armor_creature_list.py` already reads the power armor flag; the side comes from the name and the
faction the armor is tagged with, by hand where unclear). Helmets: proposed to follow the same rule as the suits (a
helmet repairs a helmet); not said by Tefa.

## 3. The order of work

1. **Build 1 (the kit):** a, b, c, d, e. Number tests first: the sum (the table of section 22: 200 points left give
   50 / 100 / 150; never above full; a donor at 0 gives 0), the class of 20 named armors against the plugin's data.
   `check_all.py` gets a check that the four patched spots still hold the game's own bytes (as the other levers have).
2. **One desk start** (with the start of rules 13 to 20, or after it): no kit -> the Repair button is dead on armor,
   alive on a gun; with a kit: the list shows every other armor carried, no power armor; the row's preview = the sum;
   after the click the condition is the preview, the donor and one kit are gone; a gun repairs as always; a merchant
   still repairs armor for caps; two of the same power armor: no button.
3. **The power armor list** for Tefa, then **build 2 (the workbench)**.

## 4. Not established

- What `0x004D4BD0` returns and whether pointing 600 armors at one list has a cost when the inventory opens.
- Whether anything else reads an armor's repair list (companions' repair? a perk?). Jury Rigging widens the list by
  its own rule: with a, armor no longer needs it; weapons keep it.
- Whether the Pip-Boy shows a "cannot repair" text of its own when b says no, or just a dead button.
- The merchant screen was not read: "merchants do not repair power armor" (FO-049) is a change there, its own piece.
- Nothing here was run.

## 5. For Tefa (no hurry; build 1 does not wait for them)

1. Where do kits come from besides the one at the start: sold by merchants, found as loot, made at a workbench, or all
   three?
2. Power armor helmets: the same rule as the suits (workbench only, a helmet repairs a helmet)?

## 6. Tefa's answers (2026-12-25, the same evening)

> so, what i thought about the repair kits, is that these can be crafted in the inventory - armor repair kit takes 5 leather and a tool you think is fitting for this job, patching things up out in the wastes. Guns repair kits take 5 scrap metal and a fitting tool, Energy weapons repair kit 5 scrap electronics and a fitting tool. also can buy from merchants and loot, but the spawn % must be reasonably low for both. i want workbench, reload bench, campfire and other Survival and crafting places to be used for something that is rare, big, expensive and so on, so they are not needed most of the time and most of the crafting will take place in the player inventory for things like food and ammo, explosives and chems, but - and i'm going to throw some ideas as i go - done in the inventory are worse. food has rads, wheres done at a cooking station or campfire removes it. Workbench made items start out with 25% more condition, or if a condition is not a factor like in case of explosives, will need less recources to make - same with repair kits, 5x recource + tool in the inventory, without tool in the workbench. workbenches are requiered for example making weapons out of blueprints - these weapons will always need to be crafted at a workbench - like the bottlecap mine or that dart poison gun. reload benches to give 1 more recources compared to inventory breakdown like scrap metal and gunpowder, which will be the only ingredients required for any ammo, just the quantity required changes, and ammo made in the inventory is surplus, where's ammo made at the reloading bench is the real deal. need to figure out what explosives need and what energy ammo needs.

> 11 yes

- **Where kits come from (`FO-062`):** made in the inventory: the armor kit from 5 leather + a tool (at a workbench: no tool); also sold by merchants and found as loot, both rarely. There are THREE kits: armor, guns (5 scrap metal + a tool), energy weapons (5 scrap electronics + a tool).
- **Power armor helmets** follow the suits' rule: workbench only, a helmet repairs a helmet.
- **The tools (Tefa left the pick to me; proposed, to be checked against the items the list really has):** armor: scissors (cutting and stitching leather); guns: a wrench; energy weapons: tweezers (fine work on electronics). A tool is kept, not used up.
- **What this changes in the design:** nothing in sections 2a to 2d (the armor kit's repair). 2e: the kit is one of three items; the recipes, the merchants' and the loot lists are `FO-062`'s job, after build 1. The wider crafting ideas of the same message are `FO-063` to `FO-067` on the board.
- **Open (asked 2026-12-25):** a guns kit and an energy weapons kit suggest that guns, too, are repaired in the field only with their kit. Is that meant, and does any gun then repair any gun, as with armor? Until answered, guns repair as the game does it.

## 7. Kit-only repair (Tefa 2026-12-25, late): what replaces sections 2a, 2c and 2d

> 6 repairs, guns and armor have to be broken down to parts at the workbench or in the inventory, again workbench gives more recources when braking down equipment and weapons than doing it in the inventory and made into a repair kit, and guns and armor can only be repaired with their respective repair kits. 3 - good picks

> the condition of the armor and weapons determines how much recources the player gets. another session is saving a bunch of fallout ideas

**Decided:** a worn gun or armor is no longer used on another item. It is broken down into parts (inventory or
workbench, the workbench gives more, the amount goes by its condition: `FO-089`), parts are made into a kit (`FO-062`),
and armor, guns and energy weapons are repaired ONLY with their own kit. The tool picks (scissors, a wrench,
tweezers) are approved. Sections 2a, 2c and 2d as written (donor armor, the 25 / 50 / 75 % share, the stub that takes
the kit) are withdrawn; "any armor repairs any armor" and the share by the donor's class are gone with them, unless
Tefa wants the class to count in the breakdown table. 2b, 2e and 2f stand.

**The revised outline `[hypothesis, nothing read anew]`:**

- **a'.** In rule 14's walk at load: every armor that is not power armor gets a repair list holding only the armor
  kit; every weapon of the Guns skill a list holding only the guns kit; every Energy Weapons weapon the energy kit;
  power armor nothing. The kit is then the ONLY thing the repair screen offers, and the game itself removes it after
  the repair (its own donor removal at `0x007B5C7B`): no stub for taking the kit.
- **b'.** The wrap at `0x00781860` stays, and matters more: the game says yes to any stack of two of the same item
  without looking at the list. Now: yes only when the matching kit is carried; power armor never.
- **c'.** The two formula stubs stay, simpler: result = target % + what one kit gives, capped at 100; the donor's
  condition plays no part. Repair skill: no part, unless Tefa says so.
- **To read first, no game:** the list function `0x007B6AA0`: does it also offer a second copy of the same item
  beside the list (then it needs its own small patch); and what a misc item's "condition" reads as when it is the
  donor (the kit has none).
- **Breaking down (`FO-089`) and making kits (`FO-062`)** are their own job: the game has no such action in the
  inventory. Until they exist, kits come from the starter kit and the console, so build 1 can still be tried.

**Open, for Tefa:** how much one kit repairs (proposed: 25 % of the item's full condition); which kit melee and
thrown weapons take (proposed: the guns kit).

Nothing here was run or built.

## 8. The kit has condition (Tefa 2026-12-26, just after midnight)

> 7 a kit has condition - once made it can be repaired with the recources it was made with. and - and that goes for all repair and lockpicking and hacking kits (scrap electronics, you pick the other 2 - used to hack anything hackable - without it hack won't start)from now - there are tiers of quality that can be crafted - recources needed will still stay the same - but once player gets to 25% 50% 75% 100% threshhold, the kits come out more durable. survival means the same for how much a player gains health, fod, h2o and hp from food consumption. repair skill affects repair kit durability.

**Decided:** a kit wears instead of being used up (`FO-090`), is repaired with what it was made from, and comes out
more durable at the skill thresholds 25 / 50 / 75 / 100 (`FO-092`; Repair skill for the repair kits). The same goes
for a lockpicking kit and a hacking kit (`FO-091`). Survival scales what food gives (`FO-093`).

**What it changes in section 7 `[hypothesis]`:** a' cannot let the game remove the kit as the donor. Either the kit is
an item record that carries condition (then the donor removal at `0x007B5C7B` has to be skipped for a kit and its
condition lowered instead), or it stays a misc item and the add-on keeps a "uses left" number per kit in its save
record. The first is closer to what Tefa described (a kit that can itself be repaired) and is the one to read for.
Not settled; nothing read anew.

**Open, for Tefa:** how much ONE USE repairs and how much it wears the kit; which kit melee and thrown weapons take.

## 9. The numbers, and a fourth kit (Tefa 2026-12-26)

> 6 agreed 7 melee needs it's own kit - there is a whetstone right in the game? then duct tape and one more 8 that idea should be saved now in it's own row and id

(Claude had asked: 6 how much one use of a kit repairs and how many uses a basic kit lasts (proposed: 25 % of the item's full condition per use, 4 uses, one more use per tier); 7 which kit melee and thrown weapons take (proposed: the guns kit); 8 what the lockpicking kit is made from, and do bobby pins stay.)

- **Agreed:** one use of a kit repairs 25 % of the item's full condition; a basic kit lasts 4 uses, one more use per
  tier (tiers at the skill thresholds 25 / 50 / 75 / 100, `FO-092`: so 4, 5, 6, 7, 8 uses `[Claude's reading of "one
  more per tier"; a kit made below 25 is the basic one]`).
- **Melee weapons have their own kit (`FO-094`):** a whetstone, duct tape and one more (proposed: a leather belt).
  So a' of section 7 points at FOUR kits: armor, guns, energy weapons, melee. Thrown and unarmed weapons were not
  named; until said they take the melee kit. Explosives are not repaired.
- **The lockpicking kit** is its own row, `FO-095`; the hacking kit stays `FO-091`. Neither is part of this design.

Nothing is open for build 1.
