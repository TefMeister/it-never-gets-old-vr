# 2026-12-23 (/pd, Opus): armor conditions, creatures and robots built and switched off; our work sorted by mod

**The game was not started, and nothing here has been run in it.** (FO-031, FO-044, FO-046, FO-048)

## What was done

1. **The creatures' own pool is out of rule 13** (Tefa 2026-12-23: creatures by their stats), before its first start.
2. **Every armor and creature of the installed list read** (`tools/core_rules/armor_creature_list.py`): 664 armors, 2,844
   creature records, templates followed for health, kind, name, abilities and worn things `[measured 2026-12-23]`.
3. **Rules 14 and 15** in `core-rules/ngo_toughness.cpp`, switched off, `[compile-verified]`; the compiled code against
   separately written sums: 664 armors and 36 kinds of hit, no difference `[verified-numerically 2026-12-23]`; every
   address and offset checked against the program file (`check_addon_sites.py`, now also for rules 13 to 15).
4. **The proposal for Tefa:** `docs/toughness-proposal.md`. **Our work by mod:** `docs/our-work-by-mod.md`.
5. **The list of what gave DR or DT** (`tools/core_rules/armor_value_givers.py`); `docs/core-rules.md` section 19.
6. Inboxes emptied: the clinic note moved to the reader's folder, the tree-wind note folded into `docs/trees-to-sway.md`,
   the unknown tag `[inferred]` replaced in 13 files, the four crashes of the deleted first list noted in `NOTEBOOK.md`.

## Corrected

- `[disproved 2026-12-23]` "Toughness, the Sub-Dermal Armor implant and Stonewall do nothing any more" (section 12, line
  20): they act through a perk step of their own that rule 13 leaves alone `[inferred-static]`.
- "Written by our plugin" (section 18) became "worked out in the game by the add-on": it follows every later update by itself.

## Not established

- Whether anything rewrites an armor's max condition after the data is loaded (the log's count and one item's condition in the game show it).
- How an item in an OLD save behaves when its max condition gets smaller; a new character is planned anyway `[hypothesis]`.
- Whether JIP LN's hit maths asks the perk step for Toughness and the others: assumed from section 17, not re-read today `[inferred-static]`.
- The shots-to-kill table leaves out skill, critical hits and headshots.
- **What would show the derivation wrong, not just a number:** `lever 14: ... armors read` far from 664, or a "robot"
  line on something that is not one.
