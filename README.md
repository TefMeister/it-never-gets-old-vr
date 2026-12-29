# It never gets old

An upcoming Wabbajack modlist.

**Our own modlist for playing Fallout 3 and Fallout: New Vegas as one game in virtual reality.** It is built up by
hand, one mod at a time, with our own rules for how the game plays. It is not a port or a VR version of anybody else's
modlist.

> **Not released yet.** VR can cause severe motion sickness and discomfort. Take breaks, and stop at once if you feel
> unwell.

## What it is

- **The game:** Tale of Two Wastelands (Fallout 3 and New Vegas in one), on your own copies of both games.
- **The VR:** KUPOkinz's Tale of Two Realities (TTWVR), used exactly as he publishes it. Whatever we change sits on
  top as a small mod of our own, so his part stays his and every change of ours can be taken out again.
- **The mods:** each one is picked, added on its own, tried and written down before the next. The full list, with
  versions and links, is in [`docs/ttw-vr-mod-trail.md`](docs/ttw-vr-mod-trail.md).
- **Our own rules** ([`docs/core-rules.md`](docs/core-rules.md)): a character starts with nothing and can only be
  maxed out by finding everything there is to find. Every stat and skill starts at 0, a skill can only grow as high as
  its stat allows, every skill has the same number of books, armor takes the damage before your health does, and robots
  need energy weapons.

## Where it stands (2026-12-28)

<!-- where it stands: copied by Lanes from the front page's row; change the row, not this line -->
**Newest (2026-12-29):** Our own upcoming Wabbajack modlist: Fallout 3 and New Vegas as one game, played in a real headset since 8 December. Our own character rules (everything starts at 0, level cap 50, skills held by their SPECIAL stat), armor as extra health, tougher creatures and robots, and 32 books for every skill run in the game on a test save. The thin branches of 103 kinds of leafy trees move a little with no drop in frame rate in the headset, and one day lasts 96 real minutes instead of 48. Newest, installed and waiting for its first run in the game: 159 kinds, dead trees too, whose branches no longer slide past each other, calmer grass, and mountains and more of the Vegas skyline on the Mojave horizon.
<!-- /where it stands -->

- **The base plays in a real headset** (since 2026-12-08): both wastelands, with our own
  fixes for the sky and the water.
- **The rules run in the game** on our test setup, on a test save, not worn in a headset yet: the starting stats, the
  points per level, the skill ceilings and the bobbleheads, and since 2026-12-27 armor that takes the damage before your
  health does, tougher creatures, robots that need energy weapons, the even skill books and the starter kit. They are
  switched off in the list itself until a new character has been played through.
- **Known faults in the rules, still to fix:** most helmets do not protect the head yet, and armor does not protect arms
  and legs from being crippled yet.
- **Built, not started in the game yet:** the changed traits, the newest swaying trees (dead ones too), the calmer
  grass, and the mountains and fuller skyline on the Mojave horizon.
- **Still to make:** repairing armor in the field, simple crafting, and the Wabbajack file itself.

[`INSTALL.md`](INSTALL.md) is the step-by-step guide for anyone. It is kept up to date while the list is being made,
and marks the parts that are not ready.

## Files

- [`INSTALL.md`](INSTALL.md): how to install it, step by step, for someone who has never modded a game.
- [`docs/ttw-vr-mod-trail.md`](docs/ttw-vr-mod-trail.md): every mod in the list, its version, where it comes from, and
  every setting we changed.
- [`docs/core-rules.md`](docs/core-rules.md) and [`core-rules/`](core-rules/): our rules, and the code that makes them.
- [`docs/our-work-by-mod.md`](docs/our-work-by-mod.md): everything we made ourselves, sorted by the mod it belongs to.
- [`docs/ttwvr-controls.md`](docs/ttwvr-controls.md): how to play it, button by button.
- [`docs/wabbajack-packing.md`](docs/wabbajack-packing.md): how it will be packed.
- [`evp/`](evp/): the link to our helper app, Enhanced VR Presence. [`tools/`](tools/): the builders and checks.
- [`modding-notes/`](modding-notes/), [`engine-research/`](engine-research/),
  [`external-research/`](external-research/), [`NOTEBOOK.md`](NOTEBOOK.md), [`FAULTS.md`](FAULTS.md),
  [`runs/`](runs/), [`reports/`](reports/), [`bridge-mods/`](bridge-mods/): the working notes. Those from November 2026
  are about the first try, described below.

## History

The project began on 2026-11-09 as an attempt to make an existing modlist, SpringHeelJon's Begin Again, work with the
VR mod. That was given up on 2026-12-06. Two days later it started again from a clean Tale of Two Wastelands, as a list
of our own. No file of Begin Again's is in it; we did read which public mods it uses, for ideas. Notes from before
2026-12-08 describe the first try, under the names it had then (`ba-ttr-vr-bridge`, Atomic Fork VR).

## Credits

- **KUPOkinz**: Tale of Two Realities (TTWVR), the VR this whole list runs on.
- **SpringHeelJon**: one of the major contributors through his work. It all started with getting his modlist,
  [Begin Again](https://www.nexusmods.com/newvegas/mods/79547), to run with KUPOkinz's VR mod, and his list showed us
  which mods work well together, the far view above all. (He has no part in this list himself and has not endorsed it;
  none of his own files are in it.)
- **The TTW team**: Tale of Two Wastelands.
- **Gerald** (Mojave Mountain Ranges), **Spifferino** (Mojave Mountains) and **FireKahuna** (Mojave Skylines - Exteriors): the
  mountains and the skyline on our Mojave horizon.
- **Every author of every mod in the list**: each mod keeps its own page and credit; they are named and linked in
  [`docs/ttw-vr-mod-trail.md`](docs/ttw-vr-mod-trail.md).
- **The Best of Times** (moddinglinked.com): the setup guide our base follows.
- **Trosski**: the see-through Mod Organizer style our look is built on. **Mod Organizer 2**, **xNVSE**,
  **Wabbajack** and their teams.
- **momusdigital and the fnvdecomp.com contributors**: [fnv_decomp](https://github.com/momusdigital/fnv_decomp)
  (CC0), the decompiled New Vegas program we read to understand the game, and
  [f3_decomp](https://github.com/momusdigital/f3_decomp) (CC0) for comparing with Fallout 3.
- **HUNK2**: [fnv-mcp](https://github.com/HUNK2/fnv-mcp) (MIT), the live connector we test with. It is not part of the
  list.
- Fonts: Racing Sans One, Alfa Slab One and the other samples in `tools/fonts/` are under the SIL Open Font License
  (licences beside them).

Please do not take questions or faults about this list to any of them. Open an issue here instead. If you should be
credited here and are not, please open an issue too.

An unofficial, non-commercial fan project. You need your own copies of both games; no game files are included.
