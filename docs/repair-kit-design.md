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
