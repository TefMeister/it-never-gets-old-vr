# All leafy trees sway, and a still tree costs what it always did (FO-024, FO-107, FO-108, FO-111)

Follows `2026-12-27-swaying-trees-joints-inside-one-mesh.md`. Same evening, `/pd` with Tefa's leave to start the game. Every number below is the
simulator at noon, not the headset; Tefa has not worn any of it.

**Worn by Tefa 2026-12-28 and the next step (branches anchored at their joint): `2026-12-28-branches-anchored-at-their-joint.md`.**

**State: installed in the real mod, on in both profiles.** 103 kinds of tree (46,704 placed copies) instead of ten; the ten-tree version is kept
outside the list, in the local work folder.

## Which trees (`tools/sway_trees/pick.py`, list `trees.tsv`)

| what | kinds | copies | done |
| --- | --- | --- | --- |
| leafy | 103 | 46,704 | joints, all pass `check_sway.py` |
| no leaves | 59 | 9,731 | later (FO-097) |
| stiff plants (yuccas and such) | 10 | 4,327 | left still |
| move by themselves already (Honest Hearts: node `leaf`, 5 degrees in 2.83 s) | 45 | 772 | left as they are `[measured from the files, 2 models read]` |
| branches hang loose from the trunk (treejoshenv, vurt_jtree04) | 2 | 142 | left out |

By source: Forested Edition 9 kinds / 39,363 copies, Vurt's Wasteland Flora Overhaul 55 / 3,007, the base game 19 / 2,262, Point Lookout 4 / 1,306,
Honest Hearts 15 / 730, Old World Blues 1 / 36. Joints 10 to 104 a tree (middle 28), 1 to 7 draws and one tree with 9, furthest tip 1.3 to 3.8 cm.
Rules that came out of looking at every kind: knotholes, decals, bark sheets and lily pads never move; the foot of a tree and its roots stay.
`treewastelandhardwood01dc` was in the first ten: it has no leaves and no copy is placed, so it is out.

**Loose files win over Vurt's `.override` archive** `[verified-live 2026-12-27, n=2 starts, NV_RedCed03 at Jacobstown]`: no archive of our own is needed.

## Why all trees at once were too dear, and the still twin

The first build (joints in 94 more kinds, nothing else changed) added 2.3 ms a picture at Jacobstown with 84 of 179 trees moving. The cost is not the
moving: a mesh with joints is drawn the dear way even while it stands still, and it drops out of the VR mod's bundling of equal meshes `[inferred]`.

So each tree file now carries its untouched mesh too (`NGOFar`, hidden) beside the jointed one (`NGONear`), and the add-on (version 2) shows the jointed
one only while the tree moves. Proof that this was the cost, one start, one spot (Point Lookout, `RobberCamp`), switched live
`[measured 2026-12-27, n=1 start]`:

| Point Lookout, 387 to 450 of our trees loaded | fps | main thread working |
| --- | --- | --- |
| every tree jointed, all in view moving (the old way) | 56.2 | 17.3 ms |
| every tree jointed, NONE moving | 59.1 | 16.4 ms |
| still ones as the original, all within 3000 moving | 70.9 to 76.2 | 12.6 to 13.6 ms |
| the same, none moving | 83.0 | 11.5 ms |

- **All joints hang on one hidden node** (`SwayJoints`), so the game skips a tree's joints at one look. By itself that gained nothing measurable
  (71.4 against 70.9); kept because it is simpler to check.
- **About 20 trees move at once, the nearest** (`iMostTrees`): with more, the reach shrinks 2 % a picture until it fits, and grows back when there
  is room; between 14 and 20 it rests, so trees at the edge do not flicker. Trees within 900 units (13 m) always move.

## The result (`fnv_profile sample`, 8 to 10 s at 250 a second)

| spot | the ten trees of the first version | all 103 kinds, version 2 |
| --- | --- | --- |
| Point Lookout, RobberCamp | 60.6 and 63.0 fps, 15.3 to 15.9 ms | **86.0 fps, 11.0 ms** (20 moving) |
| Jacobstown | 90, 7.2 ms | 90, 8.1 to 8.7 ms (11 to 15 moving) |
| pines by Springvale | 90, 8.3 ms | 90, 7.0 to 7.5 ms (3 or 4 moving) |
| west of DC, Campground01 | not measured | 90, 9.8 ms (15 moving) |

`[measured 2026-12-27, n=1 start per cell unless two numbers stand there]`. 11.1 ms is what a picture may take at 90. Point Lookout was too slow with
the ten trees already: this version makes that better, not worse. Three different runs there read exactly 83.0 fps: something other than the trees
holds that spot at 83 `[hypothesis]`, so small differences there mean nothing.
Between pictures 2 s apart the big pine changes 7.0 grey levels, the rock 1.4: it still moves `[measured, n=1 pair]`.
**Not established:** whether the changeover from still to moving can be seen in the headset (the jointed tree at rest is the same tree to 0.0001 units, but it
starts in the middle of its loop, up to about 3 cm off, from 16 m away or more), and how it feels.

## The flat game (for FO-107)

Profile `Flat trees test`: the plain New Vegas with its add-ons, xNVSE, the live connector, Vurt's Wasteland Flora Overhaul and our trees, no Tale of
Two Wastelands, no VR mod. The add-on turned on fully (`view test 1, own timing 1, tree answer 1`), 172 to 232 of our trees at Jacobstown, 8 moving, 96 fps,
3.8 ms working with trees moving and 3.9 with none: no cost to be seen `[verified-live 2026-12-27, n=1 start]`. Trees look right in the pictures; the ones
in view stood too far off to SEE them move there. A new character meets twelve pop-ups first (packs and add-ons), and the game stands still behind each.

## Wind (FO-108): found and read live

`Sky` = [0x011DEA20]; `Sky+0xCC` = wind strength 0 to 1 = the weather's first DATA byte / 255: 0.196 in the usual weather (byte 50), 0.498 after `fw E3792`
(byte 127) `[verified-live 2026-12-27, n=2 weathers]`. `Sky+0xD0` read 1.0 both times (thought to be the direction). Of 109 weathers 79 stand at 50 to 52, seven at 130 (mostly Lonesome
Road), the dust storm at 127. Written outdoors only, by `Sky::UpdateWind` 0x0063C490 `[inferred-static]`.
So the sway can grow by up to 2.6 times between calm and the strongest weather the game has. How: the copies of one kind share their curves, so the
add-on would rescale each KIND once when the wind changes `[hypothesis]`.

**The dust storm looks black at noon and that is not a fault:** HVDustStorm has colours for the night only, and Hidden Valley's scripts switch it on only from
21:00 to 6:00 `[read in FalloutNV.esm]`. By night in VR (Hidden Valley, 23:00, simulator) it looks like an
ordinary hazy night, as bright as the usual night weather `[verified-live 2026-12-27, n=1]`: no fault, but no storm to look at either. For sandstorms by day (FO-109) it needs day colours of its own.

## The crash on test jumps (F-719, FO-111), corrected

TTWVR.dll+0x467F71, in the loop that sorts its bundled meshes over several threads (function 0x467DB0, list at 0x11F4DDC0 of that run): it reads a mesh
the game has thrown away already. It takes a position jump of TWO cells east from Goodsprings (-72151, 643) to (-63219, 2600), across x = -65536, the border of the far scenery:
**4 of 6 jumps crashed**, within 2 seconds, with our new trees on and off, with and without Jacobstown before it. One cell at a time over the same border: never
(2 starts). Travel with a loading screen: never. So: test jumps one cell at a time or with a loading screen. Walking and fast travel are not known to do it.
