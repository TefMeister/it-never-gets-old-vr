# momusdigital's New Vegas mods: the newest of each, and FNVVR Reborn's unreleased work

**Status:** 🆕 new · **Priority:** low (a version check). Read on GitHub on 2027-01-02 (release lists and commit titles
only); all `[reported 2027-01-02]`.

## momusdigital: every repo, and its newest release

| Repo | What it is | Newest release | Since then |
| --- | --- | --- | --- |
| [nv-destruction](https://github.com/momusdigital/nv-destruction) | breakable cover, an xNVSE plugin (MIT) | **v2.1.0, 2026-12-23** | no commits |
| [nv-combat](https://github.com/momusdigital/nv-combat) | Fallout 4's combat in New Vegas | **v0.1.0 pre-beta, 2026-12-29** | one README commit (a link to its Nexus page) |
| [nv-workshop](https://github.com/momusdigital/nv-workshop) | Fallout 4's settlement building in New Vegas | **v0.1.0 early beta, 2026-12-27** | one commit to the players' texts (2026-12-28): the setup program has now finished on a Windows PC, and Fallout 4 needs no downgrade |
| [fnv_decomp](https://github.com/momusdigital/fnv_decomp) | New Vegas as source code | no releases | 12 commits to 2026-12-30: ten Winsock import names, thirteen read-only constants declared, a stricter check of literal values |
| [fnv_decomp_exe](https://github.com/momusdigital/fnv_decomp_exe) | builds an exe from that source and your own game | no releases | three small fixes to its run script (2026-12-28 to 12-30) |
| [f3_decomp](https://github.com/momusdigital/f3_decomp), [f3_decomp_exe](https://github.com/momusdigital/f3_decomp_exe) | the same for Fallout 3 | no releases | clean-up commits only |
| [f4_decomp](https://github.com/momusdigital/f4_decomp), [f4_decomp_exe](https://github.com/momusdigital/f4_decomp_exe) | the same for Fallout 4 | no releases | pushed 2026-12-30 and 2026-12-26; not read further, not our game |

What the three mods' own notes say about their state:

- **NV Destruction 2.1.0** adds a `[Toughness]` section to its INI (one number per kind of object; 1 is as before) and
  accepts a decimal comma. 2.0.0 (2026-12-22) was the big one: vehicles and wrecks come apart panel by panel, shacks
  sheet by sheet, barricades board by board.
- **NV Combat 0.1.0** calls itself unfinished: its makers had not started the game with it on Windows, with under an
  hour of play in all, and it has a known-issues page. Two downloads, the second builds the animations from the
  player's own Fallout 4.
- **NV Workshop 0.1.0**: 12 places in the Mojave, 531 building pieces, built on the player's PC from their own
  Fallout 4. Its setup program had finished on one Windows PC when the notes were written.

## FNVVR Reborn (df4l): work after v1.2.3, not released yet

Newest release is still **v1.2.3 (2026-12-14)**. Six commits since (2026-12-24 to 12-26):

- **Shell casings leave the weapon in the hand**, not the place the flat game's gun would be.
- **Recentre with the headset's own gesture**, and a recentre entry under its Settings > VR.

## What it means for us

- Row FO-118 ("update when he releases"): **nothing newer to install today.** The board already names 2.1.0 as out and
  not in the list.
- Row FO-119 notes NV Workshop asks for an NV Destruction newer than 2.1.0 for boards that break one by one: **that
  version is not out** as of 2027-01-02.
- The casings fix in FNVVR Reborn is the same kind of fault as "effects start where the flat gun was": worth a glance
  at our own list's casings the next time a gun is fired in the headset. `[hypothesis]` that ours shows it at all.

## Sources

- <https://github.com/momusdigital> (repo list and each repo's releases and commits, through the GitHub API)
- <https://github.com/df4l/FNVVR> (commits since 2026-12-23)
