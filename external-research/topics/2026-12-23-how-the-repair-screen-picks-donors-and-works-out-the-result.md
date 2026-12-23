# How New Vegas' repair screen picks donors and works out the result (for the field repair kit)

**Status:** 🆕 new · **Priority:** high: this is FO-047's own first step ("read how the repair screen picks donors and works
out the result"), and FO-049 (power armor only with power armor) hangs on the same spot.

Source: **fnv_decomp** by momusdigital, a public project that rebuilds the New Vegas program as readable source, released
under CC0: <https://github.com/momusdigital/fnv_decomp> (read online at its 2026-12-23 state). Addresses are that project's, for the
game program it targets. **Check them against our own program before a hook goes in** `[reported 2026-12-23]`. Described in
our own words; nothing copied.

## The chain, in order

| Step | Where | What it does |
|---|---|---|
| 1. May this item be repaired? | `InventoryMenu::IsItemRepairable`, `0x00781860` | Only weapons (form type 40) and armor (24) below 100%. Yes when there is a stack of more than one, or when the donor list (step 3) holds an item that is not worn, and is either a different form, or the same form below 100% without weapon mods. Decides whether the Repair button works. |
| 2. Open the screen | `RepairMenu::InitRepairMenu`, `0x007b7020` | Remembers the broken item, draws the header, calls step 3, sorts, focuses. |
| 3. **Who may be a donor?** | `RepairMenu::Update`, `0x007b6aa0`, which asks the player's inventory for its **"repair item group"** for the broken item's form | One call returns the list. This is where the game's "same kind only" rule lives (each item's repair list form, `REPL` in the data). |
| 4. Show the result | the list row's fill-in, `0x007b57f0` | Calls the formula (step 5) with the Repair skill and both conditions, caps it at 100%, draws it. |
| 5. **The formula** | `GamePlayFormulas::GetRepairedCondition`, `0x00648090` | better condition + a part of the worse condition + a bonus that grows with Repair skill. Five game settings feed it. |
| 6. The click | `RepairMenu::DoClick`, `0x007b5b40` | Runs step 7, then **removes one of the donor** from the player, plays the repair sound, takes the row off, closes at 99% or when the list is down to one. |
| 7. Apply it | `RepairMenu::RepairItem`, `0x007b5d80` | Runs the formula again, multiplies by the item's full health, splits one item off a stack, writes the new health. |

## What it means for FO-047

- **"Any armor repairs any armor"** is step 3 (and the same call inside step 1): the list has to come back with every armor
  the player carries. Everything after it already copes with a donor of another form.
- **"Its remaining condition is added to the player's armor"** is step 5. The formula is called in two places, step 4 (what
  the player sees) and step 7 (what is written), so changing the one function keeps the two in step. ⚠️ **Percent or
  points?** The game works in percent of each item's own full health; "remaining condition is added" in points would make a
  worn heavy armor worth more than a worn jacket. **Answered by Tefa 2026-12-23:** points, but only a share of what the donor has left,
  by the donor's class: light 25 %, medium 50 %, heavy 75 %.
- **"The kit is used up each time"** is step 6, right beside the line that removes the donor: one more removal there.
- **"Needs a kit"** is step 1: no kit, no Repair button.
- **Power armor only with power armor (FO-049)** is one more test in step 3.
- **Merchants still repair for caps:** that is a separate screen (`RepairServicesMenu`), so a change limited to the calls
  above should leave it alone `[hypothesis: its use of the formula was not read]`.
- ⚠️ **Weapons share this screen.** The new rule must look at the broken item's type first, or guns change too.

## Is there a no-hook way?

The donor rule is data: each armor points at a repair list. One list holding every armor, given to every armor, would do
"any armor repairs any armor" in the plugin alone; power armor would get its own list. That leaves only the formula, the
kit check and the kit's removal for the plugin DLL `[hypothesis: the list's size limits and TTW's own records were not
checked]`. Mods that repair armor with a kit item through scripts exist on Nexus; none of the pages found describes changing
the repair screen itself `[reported 2026-12-23]`.
