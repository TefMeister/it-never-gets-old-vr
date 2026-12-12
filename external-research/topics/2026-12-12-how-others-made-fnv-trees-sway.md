# How others made New Vegas trees sway, and what the game itself knows about wind

**Status:** 🆕 new · **Priority:** high (the current job, `[ID FO-024]` swaying branches on all 217 tree and bush
models). Read before the first Forested Edition pine trial.

## What is public

**1. New Vegas already has tree-sway mods, and they are asset-only (no plugin, no script).**
Several Nexus mods by **Ashens2014** animate New Vegas trees by replacing the tree models with versions that carry
their own looping animation `[reported 2026-12-12, from search-result summaries; the Nexus pages refuse automated
reading, so no page was read in full]`:

- *Animated Foliage for Fallout New Vegas* (AFFFNV): "animates the leaves of 18 previously static trees", described
  by its author as using "extremely simple animation methods", about 1 MB; later updates added more trees, a red
  cedar pack and Jacobstown trees.
- *Italian cypress trees Animated*: the Tops casino courtyard trees, later folded into a bigger pack.
- *Wasteland Trees Given Idle movement*: a model the page says is placed about 160 times in the unmodded game.
- *Animated Interior Decorations*: the same idea used on indoor plants.

What the pages and comments say about the cost `[reported, same caveat]`:

- They are **model replacers**: any other mod replacing the same tree models wins or loses by load order (one
  comment: install *Pruned* first and let it win the overwrites).
- One page says you have to pick between it and *Collision Meshes NVMIM*: the animated model and a new collision
  model come from the same file.
- A user comment on another tree-animation page blamed a frame drop "solely" on the animated red cedars in
  Jacobstown, a place with many of them close together.
- Users call some of the animations poor (the Joshua trees and yuccas).

**2. How such an animation is carried in a Gamebryo model.** The Nexus forum tutorial *Working with the
NiControllerManager* describes the general shape `[reported]`: a controller manager on the model's root, a named
animation sequence, and transform controllers linked to the exact nodes they move; names must match exactly or
nothing moves. In other words, each moving part has to be its **own node** in the model, which is the same cut route
3 already plans (one node per branch, pivot at the trunk).

**3. Skyrim did it in the shader instead.** The Beyond Skyrim wiki lists a "Tree anim" shader flag that moves leaf
vertices by their vertex-colour alpha (how far each vertex may sway), with a tree or leaf-animation root node
`[reported]`. Whether the New Vegas shaders have any such per-vertex sway for ordinary models is not known
`[hypothesis: no, since the New Vegas mods above all bake the motion into the model instead]`.

**4. The SpeedTree trees.** For the Oblivion-era Bethesda tree record, the Construction Set wiki describes "Rustle
Speed" and "Rock Speed" as speeds for turning the **leaf and foliage cards** about two axes, not for bending branches
`[reported]`. New Vegas's own code (the fnv_decomp project) has a SpeedTree wind call (`CTreeEngine::SetWind`) fed
from the game `[reported, read in the decomp's repository viewer]`. So the 9 SpeedTree records the tree list leaves
out probably flutter their leaves in the wind but do not sway their branches `[hypothesis]`.

**5. The game keeps a wind strength and direction.** fnv_decomp's `Sky` class has `fWindSpeed` and `fWindAngle`
(with an `UpdateWind()`), and `BSTreeManager` has its own `fWindSpeed` `[reported 2026-12-12, decomp headers; the
offsets there come from the Xbox debug files and must be checked against the PC program before use]`. That is the
"later from the weather" input the board row already plans.

## Why it matters here

Route 3 (our own add-on moving each branch node every frame) and the asset-only route above need the **same model
cut** (one node per branch, pivot at the trunk). They differ only in what moves the nodes:

| | Looping animation baked into the model (what the New Vegas mods do) | Our add-on, every frame (route 3) |
| --- | --- | --- |
| Needs our plugin running | no | yes |
| Uneven rhythm | only as long a loop as the file holds; a long loop with branch periods that do not divide evenly looks uneven | free, any rhythm |
| Follows the weather | no (a fixed loop) | yes, from `Sky` wind speed and angle |
| Cost per frame | the engine's own animation update for every placed copy in view | our code's loop over every placed copy in view |

Two things to keep from the others' experience whichever way is chosen `[inferred-static]`:

- **Collision:** keep the original collision in the new model (the board already says so); the NVMIM clash shows
  what happens when a tree replacer ships its own.
- **Dense groves cost frames:** the Jacobstown red cedar report is the warning. Measure the trial pine where many
  copies stand together (the Springvale pines), not one tree alone, and keep the sway off beyond a short distance.

## Next step

At the trial pine, after the cut: try both drivers on the same cut model if cheap (a short baked loop in the model,
then our add-on), measure the frame cost of each in the Springvale grove, and pick. Before relying on the wind
fields, find their PC offsets with `tools/fnv_where.py` (decomp names first, as the board asks).

## Sources

- Ashens2014, Animated Foliage for Fallout New Vegas — https://www.nexusmods.com/newvegas/mods/72237
- Ashens2014, Italian cypress trees Animated — https://www.nexusmods.com/newvegas/mods/72312
- Wasteland Trees Given Idle movement — https://www.nexusmods.com/newvegas/mods/72597
- Animated Interior Decorations — https://www.nexusmods.com/newvegas/mods/72413
- A tree-animation mod page whose comments name the Jacobstown red cedar frame drop — https://www.nexusmods.com/newvegas/mods/79502
- Nexus Mods forums, "Tutorial: Working with the NiControllerManager" — https://forums.nexusmods.com/topic/984792-tutorial-working-with-the-nicontrollermanager/
- Beyond Skyrim wiki, NIF notes listing the "Tree anim" shader flag — https://wiki.beyondskyrim.org/wiki/User:Gamma_Metroid/sandbox
- UESP Construction Set wiki, Tree (Rustle Speed, Rock Speed) — https://cs.uesp.net/wiki/Tree
- momusdigital and the fnvdecomp.com contributors, fnv_decomp (`include/Sky.h`, `include/BSTreeManager.h`,
  `include/CTreeEngine.h`) — https://github.com/momusdigital/fnv_decomp
