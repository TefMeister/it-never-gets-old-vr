# Wind values in the decomp, and what the SpeedTree trees probably do (/gr, 2026-12-12)

For the board row `[ID FO-024]` (swaying branches), which says: *"one strength setting (later from the weather)"* and
*"Unchecked: the 9 SpeedTree (.spt) plant records (62,638 copies) are assumed to move already."*

- **Weather input:** fnv_decomp's `Sky` has `fWindSpeed` and `fWindAngle` and an `UpdateWind()`; `BSTreeManager` has
  its own `fWindSpeed` `[reported, decomp headers; offsets are from the Xbox debug files, check the PC ones with
  tools/fnv_where.py first]`. Our sway add-on can read strength and direction from there.
- **SpeedTree trees:** the Bethesda tree record's "Rustle Speed" and "Rock Speed" turn the leaf cards, not the
  branches (Construction Set wiki), and the game feeds SpeedTree a wind value (`CTreeEngine::SetWind`). So those 62,638
  copies most likely flutter leaves but do not sway branches `[hypothesis]`. One look at a SpeedTree tree in wind
  would settle the "assumed to move" line.

Suggested change: replace the "assumed to move already" line with "leaves only, probably; look once", and name
`Sky` wind speed and angle as the weather input. Detail and sources:
[`external-research/topics/2026-12-12-how-others-made-fnv-trees-sway.md`](../../external-research/topics/2026-12-12-how-others-made-fnv-trees-sway.md).
