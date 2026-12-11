# Iteration 400 / Probe 439 — upper pre-onset interval

Status: complete

The registered visit budget was exhausted and the continuous equal-direction cover remained unresolved in this iteration.

The conjugate electron-phase direction for `(+,+)` is excluded throughout `[257.5°,259.3°]` under the original 314 physical gates, exactly zero lightest mass, common `|Mee|=3 meV`, both atmospheric scalar windows, and the JUNO solar window. The independent equal tau-direction alternative is not excluded. After the preregistered 100,000 visits, all 78,596 pending boxes belonged to that alternative. Their outward tau-probability projection is `[0.5066496812499999,0.51453179375]`. The ratio, reactor and phase projections remain the full starting ranges.

The proof uses conditional interval Newton contraction only for the equal-direction branch and the 355 dependent splitting enclosures for both directions. The conjugate direction was disposed of in 26 leaves (24 electron-direction cuts and two solar-splitting cuts). The covered portion of the equal-direction queue included 4,608 empty Newton intersections and 6,037 solar-splitting cuts. The run did not produce a counterexample and does not establish a lower bound beyond the earlier `257.5°` full exclusion. A useful next test would isolate the equal tau direction as a ratio-only relation before applying atmospheric and solar monotonicity in reactor and phase.

Reproduce with `python experiments/2026-12-11-iter400/pre_onset.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter400/output-pre-onset.json) · [Full compressed residual](../../experiments/2026-12-11-iter400/remaining-pre-onset.json.gz).
