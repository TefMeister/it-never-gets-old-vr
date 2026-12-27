# Swaying trees: joints inside one mesh, and a gate that moves only what is seen (FO-024, FO-084)

**Later the same evening: all 103 leafy kinds, still trees at no extra cost, a flat start: `2026-12-27b-all-leafy-trees-and-the-still-twin.md`.**

Tefa, 2026-12-27: only trees with leaves; every thin branch moves from ONE joint; each branch its own animation, angle
and sway length; very little movement, just visible when looked at; must not cost performance; look at shop signs,
playground swings and leafless trees too; **ask before starting the game**, then put the test tree in front of the player.

**State: built, checked as files, never started in the game.** Nothing below marked `[inferred-static]` has been seen running.

## How a tree is made (`tools/sway_trees/`)

- NOT one object per branch (that would be 40 to 100 things to draw per tree). The tree keeps its few meshes; joints go
  inside, every corner belongs to exactly one joint, the trunk to a still one. The game's own NCR flag is the same kind
  of thing: a still object (STAT) with a joint-moved, looping mesh `[measured]` (read from its files).
- `branches.py` finds trunk and branches by which pieces touch; `sway.py` adds the joints and a looping path per branch
  (24 keys, two uneven directions, loops of 6.5 to 13 s, 0.2 to 2.2 degrees, tips 6 to 8 cm at most); `check_sway.py`
  reads the result back with separate code; `build_mod.py` does the whole list; `to_blend_data.py` + `blend_tree.py`
  make a Blender file with one bone per branch and its curve, to look at and to tune.
- Changed in a model: the flag "animated" on, joints under the root, the shader's "joint-moved" flag, the root's name
  (`NGOSwayTree`, how our add-on knows it). Untouched: every vertex, picture, colour, collision, and the far-away `_lod` models.
- Ten Forested Edition trees pass `[verified-numerically]`: at rest every corner is where it was (0.0001 units), no
  face lost, loops close, nothing solid at the foot moves, collision the same.
- The `treedead01DC..05DC` of the Forested Edition are dead by NAME only: they carry leaves or needles. `treestump01DC`
  is a juniper. `vurt_yucca` is a plant in a flowerpot (the pot swayed): left out.

| Joints at most | Draws per tree (was 2 to 4) | What it means |
| --- | --- | --- |
| 17 | the same as before | neighbouring thin branches share a joint on 8 of the 10 trees |
| 35 | 1 to 2 more | most branches their own |
| no limit (24 to 101) | 2 to 5 more | every branch its own, exactly as asked |

Which one ships is decided by the frame cost in the game, not here. 18 joints per draw is what the joint shaders are
sure to hold; the game's own files show up to 29 in one draw `[hypothesis]` that more fits.

## Why it needs an add-on (`sway-trees/ngo_sway_trees.dll`)

- `TESObjectCELL::UpdateManagedNodes` (0x00551890) updates EVERY animated piece of scenery in the loaded land every
  frame, wherever the player looks. Only the game's own SpeedTree plants (record kind 0x25) are skipped when out of view
  `[inferred-static]`. This explains the frame drop reported in Jacobstown with an animated-foliage mod `[hypothesis]`.
- The add-on points three CALLs there at itself: one of our trees answers "tree" (0x00551CD5), the view test is ours
  (0x00551CE9: within 3,000 units and in a wide cone, always within 900), and each copy gets its own place in the loop
  (0x00551D0E), so neighbours never move as one. A CALL that is not the game's own any more = nothing is on, and logged.
- The camera it uses is the one the game hands its SpeedTree test (0x011D5C44, set in one place). Whether that is the
  headset's view in TTWVR is not known: to look at in the first run.
- The game clones a model without renaming its root, by the code. The log's first line with "0 swaying trees" while one stands there
  would mean the name is lost; the trees then still sway, only never skipped.
- `g_ngoSway` (exported): on/off, trees seen, trees moved. For measuring with the gate on and off in the same spot.

## Swings, signs, leafless trees

- Playground swings, seesaws, merry-go-rounds: a mod exists, Ashens2014's *Animated Park Equipment Pack* (New Vegas
  mods/72264, Fallout 3 mods/24685 on Nexus) `[reported]` from search results: page, version, permission and TTW not checked.
- Hanging shop signs: no mod found that moves them, only neon replacers `[reported]`. The same joints would do it.
- Leafless trees: the same tools fit; not tried. Few copies; after the leafy ones.
- Others with moving foliage: New Vegas mods/72237 and 79502 (the second with a reported drop to 30 fps in Jacobstown).

## First starts, 2026-12-27 evening (simulator, test profile, the Save 5 copy, core rules add-on switched off for the run)

- Start 1: the add-on's three CALLs were the game's own with the whole list loaded: `on: view test 1, own timing 1, tree answer 1`
  `[verified-live 2026-12-27, n=1]`. The counting never reported: the add-on asked xNVSE for interface 3 (the command table) instead of 2
  (messages). Fixed the same evening.
- **Do not conjure one of these trees into the world.** `fnv_place at` with VurtsTreeDead04 (14008696) crashed the game at once: reading
  0x3EC, 0x008256D0 < 0x006FCFB1 < 0x00548905. That is the game's step "hide this tree's far-away stand-in", at the start of
  `AttachReference3D`, before the model is attached, so our joints were not reached `[inferred-static]` from the call trace. Whether the
  original still tree crashes the same way was not tried. For a look: stand the player in front of a tree that is there already.

- Start 2, counter fixed: `104 swaying tree(s) in the loaded land, 25 moved` standing by the pines at (-11700, -16000, 13400)
  `[verified-live 2026-12-27, n=2 starts]`: the view test lets about a quarter move. Between nine pictures 60 frames apart the crowns change
  2 to 7 times as much as rock and trunks, trunks stand still, no gaps or stretched leaves `[measured, n=1 spot]`. The view itself drifts a
  little (rock changes 2 to 5 too), so how much a branch moves was not measured. **No frame time numbers yet**: Village was running at the
  same time in another window (this game fell to 32 frames a second, Village to 25), so nothing measured then counts.
- **The black headset picture (Tefa saw it) was our desk add-on, not the trees**: TTWVR 1.3h4 asks for its eye pictures with one more use
  than 1.0.0 did (simulator log: usageFlags 0x25, was 0x21), and `desk-shim/shareable.cpp` only accepted the old shape. Fixed; the next start
  made all six 4096x3456 pictures shareable and the simulator showed the world live `[verified-live 2026-12-27, n=1 start]`. Desk runs only.
- **Only the branches move** `[measured, n=1 pair, live headset picture 2 s apart]`: mean change rock wall 0.08, near rock 0.15, juniper
  trunk 1.6, against juniper crown 15.9, aspen crown 19.8, pines 10.8 (grey levels of 255). How far a branch travels to the eye, and whether
  it looks right, is Tefa's to judge.
- The game's own flat window covers the whole monitor and stays black on a desk run. `tools/desk_windows.ps1`, started beside the game,
  keeps it small at the back and puts the headset picture in the free middle, without taking the keyboard.

- **What the trees cost** (standing by the pines, noon, simulator capped at 90, headset picture live; "working" = the main thread's time per
  picture that is not a wait, from `fnv_profile sample` 12 s and 8 s at 250 a second):

  | trees | joints per tree | draws per tree | working, per picture | more than still trees |
  | --- | --- | --- | --- | --- |
  | original, still | none | 1 to 2 | 6.94, 6.98, 7.00 ms (2 starts) | |
  | 17-joint set | 17 to 19 | 1 to 3 | 7.46, 7.71 ms (1 start) | +0.6 ms |
  | 35-joint set | 24 to 37 | 2 to 5 | 7.86, 8.08 ms (1 start) | +1.0 ms |
  | a joint for every branch (installed) | 24 to 102 | 4 to 7 | 8.56, 8.42, 8.70 ms (2 starts) | **+1.6 ms** |

  `[measured 2026-12-27, n as in the table]`. All sets held 90 frames a second; a picture may take 11.1 ms at 90. The card: 38 % without, 41 %
  with. One more start of the full set (18:06) read 10.99 ms and 85 frames a second while sampled; two later starts did not repeat it, cause
  not found. The core rules add-on was off in the starts of 18:03 to 18:09 and on in the later ones: the still trees read the same both ways.
  The frame counter alone hides all of this, every run sits at the simulator's ceiling.
- The cost grows with the trees in view and with every further kind of tree given joints; these ten kinds hold the six most placed ones.
- **Moving them is cheap, drawing them is not:** the view test on 0.50 ms, nothing moving 0.39, everything moving 1.36 to 1.39 in
  `post_render` (`g_ngoSway[0]` = 1 / 2 / 0, two rounds, one start) `[measured, n=1 start]`. The view test is worth keeping.
- That start (18:00) ran at 55 to 58 frames a second, the card at 77 to 87 %. The next start of the same trees held 90, so its whole-frame
  numbers do not count; Village had been running in another window until about then `[hypothesis: that was the cause]`.
- Quitting a run with the still trees froze the game on its way out (n=1; known from 2026-12-22, inside the VR mod): not our trees.
- The first screenshot after a start can come out black while the headset picture is live: take a second one before judging.

## Half the sway, on in the play profile (Tefa 2026-12-27, evening)

Tefa: *"yes, switch the swaying trees on in my game, but reduce the sway by 50 %"*. `build_mod.py` has a strength now (`STRENGTH = 0.5`, or
`--strength`); same joints, same loops, half the angle: the furthest branch tip travels 3.1 to 3.5 cm, was 6.5 to 6.6 on the two trees compared
`[verified-numerically]`, 10 of 10 trees pass `check_sway.py`. Only numbers in the animation differ from the set that ran in the game, so its cost should
be the same `[inferred-static]`; the half-sway files were not started. On in both profiles, above everything that carries the same trees.

## A standalone mod (FO-107): what is known

- `ngo_sway_trees.dll` asks for the game's own program (1.4.0.525) and xNVSE, nothing from the VR mod `[inferred-static, read in the source]`. Never
  started in the flat game.
- The ten trees so far all come from the TTW DC Flora Overhaul, Forested Edition: that needs Tale of Two Wastelands. For New Vegas alone the trees of
  Vurt's Wasteland Flora Overhaul come first; they sit in its .bsa.
- The tree models are Vurt's (the Forested Edition converted by hadesTTW). Their terms were not read: the Nexus pages refuse automated reading. Two ways:
  a small program that puts the joints into the trees the player already installed, so nobody else's file is shipped; or finished trees, with a yes
  from the authors. **Decided (Tefa 2026-12-27): the program**, *"small program that just modifies vurt's mods"*.

## Next

1. DONE 2026-12-27: the first look and the frame cost (above). Tefa says whether the movement looks right and which set stays.
2. Then the rest of `docs/trees-to-sway.md`: Vurt's Wasteland Flora Overhaul, the base game's and the add-ons' leafy trees.
