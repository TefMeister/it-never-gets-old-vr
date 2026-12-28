# Pieces that meet move as one; the dead trees; calmer grass (FO-024, FO-097, FO-114)

Supersedes the method, the numbers and the "Not right yet" list of `2026-12-28-branches-anchored-at-their-joint.md` (its set `out5` was never installed).

Tefa, 2026-12-28 evening: *"please re-do the tree branches, where it connects so that branches don't shift, just connect and sway"*,
*"please also add the dead trees, if they were not alrady"*, *"another thing that needs to be done, is sway on grass, it has to be much more subtler than it is right now"*.

**State: installed in the real mod, on in both profiles. The game has NOT been started with it** (another game was running on this PC). The set
Tefa wore on the night of 27 to 28 December is kept in the local work folder (`out4`).

## What the anchored set still had wrong `[measured from the files]`

Its test only looked at the CORNERS of the models. A branch is a picture made of a few big faces, and its limb and its neighbours go through the middle
of those faces, where there is no corner. `tools/sway_trees/slide.py` looks there: every spot where an edge of one piece goes through a face of another,
and how far the two surfaces slide past each other (units of 1.4 cm, 95 % of the spots / the worst one):

| | set worn 2026-12-27 | anchored set (`out5`) | now |
| --- | --- | --- | --- |
| `treedead01dc`, with leaves | 1.61 / 3.08 | 1.59 / 3.08 | 0.12 / 0.45 |
| `treewastelandevergreen03dc`, with leaves | 1.25 / 2.34 | 1.10 / 2.34 | 0.05 / 0.28 |
| `treedead03dc`, with a limb | 1.67 / 2.72 | 1.44 / 2.72 | 0.07 / 0.24 |
| `treedead02dc`, with the trunk | 0.50 / 1.56 | 0.25 / 0.60 | 0.12 / 0.17 |

The tips travel 2 to 3 units, so the sliding was as large as the sway itself. Cause: every branch had a joint and a path of its own, and in these
crowns the branches go right through each other. No care at the foot of a branch can mend that.

## The method now

- `settle.py`, `together`: branches that cross along a good part of their length share ONE joint; at most 17 a tree (with the still one that is what one
  draw holds, so every mesh is one draw again).
- `settle.py`, `settle`: the shares of all corners are solved in one go (least squares): as near as possible to what each branch would like, with both
  sides of every meeting going the same way, spread along the mesh so nothing gets a kink; four shares a corner, solved again after the small ones go.
- `sway.py`, `gain`: agreeing makes a tree calmer, so its joints turn wider until it sways as far as before, but never so far that the last bit
  of sliding shows. A tree that would slide or stretch too much is turned less.
- `branches.py`, `planted`: reeds and low bushes have no trunk; they are held at the ground.
- `limbs.py` (FO-097): a dead tree that is one solid mesh. Distance along the wood from the ground, then from the tips inwards: where two parts
  join there is a fork. A limb thinner than 0.35 of the trunk's foot sways, share 0 at its fork and growing over 85 % of its length.
- `trees.tsv` has one number per tree now: 1 for leafy ones, 0.7 for bare ones ("a little bit").
- `check_sway.py` measures the meetings in the middle of faces too (95 % under 0.2 units, none over 0.6), and that solid wood does not stretch.

Speed: the same cut is found about twice as fast (proven equal to the old code on ten kinds), one thread per tree.

## The build

159 kinds, 55,524 placed copies (it was 103 kinds, 46,704 copies): 56 kinds more, nearly all of them bare trees. Every one passes `check_sway.py` `[verified-numerically]`.

| | set worn 2026-12-27 | now |
| --- | --- | --- |
| draws, one of each of the 103 kinds added up | 428 | 286 (the untouched originals: 286) |
| furthest tip, middle of those 103 kinds | 3.1 cm | 2.6 cm |
| furthest tip, middle of the 56 new kinds | - | 1.9 cm |
| sliding over all 159 kinds | up to 3 units on the kinds measured | 95 %: at most 0.13; the worst spot: 0.45 units (6 mm) |

Clearly calmer than before: the Joshua trees (0.5 to 0.7 units, were 1.1 to 1.5), the leaf-only bushes of Zion (0.6, were 2.1): their pictures cross the wood or each other everywhere.
A full build takes about 4 minutes on half the processor with other work beside it.

Left out: `dlc04tree02` (594 copies: its limbs are sawn off and closed with a mesh the game cannot bend), `treewastelandhardwood02` (309, no loose or thin limb),
`treedead05` (83, a broken stump: only the whole of it could move), `treewalloasis02` (52, a wall of thick stems), `vurt_jtree04` (15, its branches hang loose).

**Corrected:** the three swamp canopies (`dlc04swamptree01..03canopy`) are NOT leaves on another model: each holds its own trunk and limbs `[measured]`. So the plain swamp
trees could get joints as well, and did.

## Grass (FO-114)

`[Grass] fGrassWindMagnitudeMin` 5 to 1.25 and `fGrassWindMagnitudeMax` 125 to 31.25 in `falloutcustom.ini` of both profiles: a quarter of the game's own.
Both names are in the game's program `[measured]`; that they set how far the grass leans is `[inferred-static]` from the names, not seen yet. If a quarter is
not right, these two numbers are the knob (keep Max at 25 times Min).

## Still to see in the game

- The joints from close by, a dead tree, the grass; the cost at the spots of `2026-12-27b` (a third fewer draws, so it should be lower `[inferred-static]`).
- A tree that joins or leaves the 20 that move jumps from its still shape to where its sway is at that moment, up to 4 cm `[inferred-static]`. If Tefa sees a
  far tree twitch, that is it, and it is the add-on's to mend, not the models'.
