# Swaying trees as a mod of its own: the plan (FO-107)

Written 2026-12-27, **for Tefa's yes, nothing of the program is built.** Decided already (Tefa 2026-12-27): *"small program that just modifies vurt's mods"*.
What it stands on: the trees and the add-on work in the plain flat game with only xNVSE and Vurt's mod (`modding-notes/2026-12-27b-...`).

## What the player does

1. Installs Vurt's Wasteland Flora Overhaul (and, with Tale of Two Wastelands, the DC Flora Overhaul), as always.
2. Starts our program. One window: it shows which tree mods it found, a slider for how much the trees move, and one button.
3. About a minute later there is a new mod, "Swaying Trees", to tick in Mod Organizer, or a zip for Vortex.

## What the program does

- Finds the game and the mod manager by itself; asks for the folder when it cannot.
- Reads the trees out of the player's own files, loose or packed. **It never changes a file it did not make.**
- Puts the joints in, checks every tree with the second program we use ourselves, leaves out and names every tree that fails.
- Writes the finished trees, our add-on and its settings into one folder. Taking it off = untick or delete that folder.

## What is in the download

Our program and our add-on. Nothing of Vurt's, nothing of the game's. The page thanks Vurt and hadesTTW by name and links to their mods.

## How it is built

The tools of `tools/sway_trees/` are the parts (reading packed files, finding branches, joints, checks). First version: these packed into one program that
needs nothing installed. Known risk: such packed programs are sometimes reported by virus scanners by mistake; if that happens, the same steps are written
again as a native program.

## Order of work

1. The program without a window, run on the flat test profile: same trees as ours, byte for byte. 2. Finding the game and the mods. 3. The window. 4. A start in the
flat game, standing close to a tree. 5. A stranger's PC. 6. The page.

## For Tefa to decide

1. The game's own leafy trees as well (39 kinds, for people without Vurt's mod), or only Vurt's? Proposed: both, a tick each.
2. The slider's middle: the half sway chosen for the VR list, or a little more for a flat screen, where 3 cm is hardly seen? Proposed: a little more, looked at together.
3. The name on the page. Proposed: "Swaying Trees for Vurt's Flora Overhaul".
