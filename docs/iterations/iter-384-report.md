# Iteration 384 / Probe 423 — negative sign pairs in the phase gap

Status: complete

The 376 outward interval proof closes both negative-102 sign pairs on `[255.1°,256.25°]` with the original 314 angular, ratio and reactor gates and exactly zero lightest mass. For `(−,−)`, a common 3 meV magnitude is incompatible with the atmospheric union `[.002450,.002592] eV²`. For `(−,+)`, class 120 has strictly larger magnitude than class 102 without any atmospheric or solar scale filter. Both masses share a positive scale factor, so the normalized sign of the difference does not depend on the scale. The bound at reference `.002514 eV²` is `0.000421138712 meV` and is a conservative interval proof margin.

The `(−,−)` cover closed in 2,832 visits, with 856 tau-direction, 550 scalar mass and 14 solar-angle cuts. The `(−,+)` cover closed in 4,088 visits, with 1,916 strict ordering and 132 solar-angle cuts. Both left zero unresolved boxes. No solar-splitting cut was applied.

Composing with 340 and 326 below the gap and 376 above it excludes the two negative-102 pairs over `[254.9°,257.5°]` under the stated assumptions. Adding the `(+,+)` results from 367, 381 and 355 leaves only the `(+,-)` sign pair as a candidate for a common 3 meV match when imposing both atmospheric windows and the JUNO solar window. This disjunction does not establish a match for `(+,-)` at every phase or for all full charged/quark gates.

Reproduce with `python experiments/2026-12-11-iter384/gap_negative_signs.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter384/output-gap-negative-signs.json).
