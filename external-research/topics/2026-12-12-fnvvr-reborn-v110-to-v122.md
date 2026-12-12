# FNVVR Reborn v1.1.0 to v1.2.2: a touchable Pip-Boy, magazine and slide on A, a decals-off performance mode

**For:** our own TTW VR list. FNVVR Reborn (df4l) is the second New Vegas VR mod we track (topics of 2026-11-14,
11-21 and 11-25); KUPOkinz's TTWVR stays the VR mod this project builds on. Ideas only, nothing to install.

## What changed [reported 2026-12-12, the release pages v1.1.0 (11-26), v1.2.0 (11-29), v1.2.1 (11-30), v1.2.2 (12-07)]

- **Consumables by hand (v1.1.0, optional, needs Hit's B42 Inject Anim Pack):** an aid item from the quick wheel goes
  into the left hand; bring it to the mouth to drink or eat, to the thigh or forearm for a syringe; take a cap off
  with the other hand. Also: three revolvers reloadable by hand.
- **Pip-Boy by touch (v1.2.0):** the right index finger works the Pip-Boy screen: tap to pick, slide to scroll,
  touch the tabs; hold still on an item to drop it; on the map, tap twice then slide to zoom. v1.2.2 fixed the lower
  lines of long lists not reacting.
- **Guns (v1.2.0, v1.2.2, suggested by KainClozed):** A sends a locked-back slide home once a fresh magazine is in;
  optionally A drops an empty magazine, and opens or closes an empty revolver; the wrist flick that opens a revolver
  now needs a real roll of about 45 degrees in a fifth of a second, so swinging the arm no longer opens it.
- **Performance mode (v1.2.2, off by default):** hides the world's decals (road markings, grime, bullet holes,
  blood), as the console's `tdr` does, for frames outdoors on modest hardware.
- **Name entry on a laser keyboard (v1.2.1)**, **fast travel by a short tap on the map (v1.2.1)**, **turn to someone
  speaking from behind in a dialogue with the stick (v1.2.2)**, **no turn when the lockpick stick is still held as the
  lock opens (v1.2.2)**, **the use prompt goes to the hand pointing where you look (v1.2.2)**.
- **Mod compatibility (v1.2.0):** Just Loot Menu, with the list floating above the container you point at; v1.2.2
  fixed a black screen with it under OpenXR.
- **New known issue:** Gomorrah's roof flames lose parts in one eye, in the shape of nearby models; the cause named is
  **the soft-particle shader of Vanilla Plus Particles** (whole without it).

## Why it matters here

- **Vanilla Plus Particles:** Begin Again shipped it and our list may take it over. A one-eye particle fault caused by
  its soft-particle shader is worth checking under TTWVR too (soft particles read the depth picture, the same family
  of fault as the earlier depth-reading suspects) `[hypothesis: not checked under TTWVR]`.
- **The decals switch:** a cheap frame-rate lever to try if the outdoors is short of frames; note it would not hide
  the floating paper sheets of `[ID FO-023]`, which are ordinary placed objects, not decals `[inferred-static]`.
- **Board candidates if Tefa wants them (ideas, his call):** eating and drinking by hand, Pip-Boy by touch, magazine drop and slide release on a
  button, the revolver flick that ignores arm swings, turning to a speaker in dialogue.

## Sources

- df4l, FNVVR Reborn releases v1.1.0 to v1.2.2 — https://github.com/df4l/FNVVR/releases
