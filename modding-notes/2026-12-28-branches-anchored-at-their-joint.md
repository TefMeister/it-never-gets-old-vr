# Branches anchored at their joint: built, passes its checks, never started (FO-024, FO-097)

**Superseded the same day by `2026-12-28b-pieces-that-meet-move-as-one.md`: this set was never installed, its check missed most of the sliding, and point 2 below (the swamp canopies) is wrong.**

Tefa wore all 103 kinds in the headset, night of 2026-12-27 to 28 (the half-sway set installed 2026-12-27 ~20:40):

- *"it looks so much better than just still static trees!"*, *"it does look so good though"* `[reported, n=1]`
- *"it stays smooth i see no dips in framerate what so ever"* `[reported, n=1]`
- To fix: *"what the branches must not do, is slide around, what i mean by that is that the cut off point where the joint is, that spot must always
  stay anchored and move from that point onward"*.
- Next wish: *"small branches on dead trees should sway a little bit as well, when they are completely still it's just doesn't look good"* (FO-097).

The run: 17 minutes, 23:57 to 00:14, headset at 72 pictures a second (so a picture may take 13.9 ms, not the 11.1 of the simulator's 90), 155 % with DLSS
Quality; card 32 %, 48 degrees in the middle `[measured, collector]`. For its last minutes a tree build ran beside it at the lowest priority (processor up to 71 %).
The game crashed on its way out after Tefa's own quit, at ntdll+4E938, the same spot as desk runs of 2026-12-27 (F-514, FO-043) `[measured, n=1 in the headset]`.

**State: NOT installed. The game was not started with any of this.** Both profiles still run the set Tefa wore. The new set lies in the local work
folder as `out5` (the installed one is `out4`).

## What was wrong `[measured from the files, the 14 most placed kinds]`

Every branch was one stiff piece turning around one estimated point.

- What touched the trunk away from that point slid: up to 0.2 to 1.5 cm on most kinds (a foot up to 153 cm from its joint on `treedead05dc`).
- Pieces that share a place but hung on different joints slid past each other: up to 3.6 cm (`treedead03dc`), 3.2 cm (`treejoshdnv`: two crossed
  leaf pictures of one tuft had a joint each). The tips travel about 3 cm, so both can be seen.

## The fix: `tools/sway_trees/anchor.py`

- A corner now follows its branch by a SHARE: 0 where the branch meets the trunk (and everywhere it touches the trunk or is inside it), growing to 1
  over the first 40 % of its length. The rest of the share is the still joint. The branch bends out of its foot instead of turning as a stick.
- Leaf corners within 1.5 units of a limb take the limb's shares at that very spot. Corners of different pieces within 1 unit share one mix.
- `branches.py`: neighbours that share a joint keep their own feet (`feet`); a draw holds 17 branches and the still joint.
- `sway.py`: up to four shares a corner; faces are packed into draws by the joints they need.
- `check_sway.py` has Tefa's rule as a test of its own: what is within 0.8 units of the trunk moves less than 0.05 units, touching pieces slide less
  than 0.07. Tried on two of the installed trees: both FAIL it (0.15 at the foot; 1.97 slide), the new ones pass `[verified-numerically]`.

## The build (`build_mod.py`, 102 of 103)

| | installed set | anchored set |
| --- | --- | --- |
| furthest tip, middle of all kinds | 3.2 cm | 3.2 cm |
| draws, one of each kind added up | 426 | 433 |
| share of corners that move | 72 % | 56 % |

`[verified-numerically]`. So the cost should be the same `[inferred-static]`, not measured. Seven kinds need one draw more.

**Not right yet:**

1. `v_reeds.nif` (65 copies) fails: it hardly moves now (0.29 units). A clump of reeds has no trunk; its "trunk" is one of the reeds. It has to be
   held at the GROUND instead. The same goes for `v_reeds2`, `v_reeds3`, and to look at: `vurt_mojavebush`, `vurt_creosote`, `vurt_creosote2`.
2. **Leaf models that hang on ANOTHER model.** `dlc04swamptree01canopy`, `02canopy`, `03canopy` (1,136 copies) are the leaves of `dlc04swamptree01..03`,
   a model of their own that stands still. The tool holds the leaves at a clump of leaves, not at the real limbs. The wood model has to be read with
   them as the still part (same origin `[hypothesis]`, check that they overlap). Those three wood models then stay OUT of the leafless job, or limbs and
   leaves move apart. Also look at `dlc04swampcanopy01` (tip 2.3 to 1.1 cm, 126 to 32 corners moving) and `nvdlc02bush*leavesonly` (336 to 112).
3. `joint_sheet.py` and `to_blend_data.py` still think in one joint per corner: the sheet colours a corner by any joint it has a share of, the Blender
   file loses the shares.

## Leafless trees (FO-097): what the 59 kinds are `[measured, survey.tsv]`

- About 37 kinds have loose branches, and the tool cuts them as they are: `treewastelandhardwood01` (2,721 copies), `dlcanchtreewastelandevergreen01` (1,398), the four hedgerows
  (1,444), `treewastelandevergreen01` (287), `dlc04tree01` (248), Vurt's thin, bent and burnt pines, the sassafras. The three swamp trees: see above.
- About 16 kinds are ONE solid mesh, no loose branch: `dlc04tree02` (594), `dlc04treedead02..04`, `treedead01..05`, `vurt_deadtree01`, `04`, `05`,
  `vurt_desertdeadtree`. With shares a mesh no longer has to be cut: find the thin ends INSIDE it (distance along the mesh from the foot, cut into rings, how thick
  each ring is; a thin part beyond a neck is a branch) and let the share grow from the neck. Not tried `[hypothesis]`.
- Only the small branches, a little: proposed 0.35 where the leafy ones have 0.5. `trees.tsv` needs a column for it.
- About 20 trees move at a time, whatever the kind: the bare ones will share that number with the leafy ones.
