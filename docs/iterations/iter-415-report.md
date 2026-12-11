# Iteration 415 / Probe 454 — operator catalogue at same-sign onset

Status: complete

Class 120 did not produce a verified completion at the padded 398 `(+,+)` onset point after broadening the deterministic screen to all 29 discrete operator representatives. The 232 operator/sign/orientation components each used 132 proposed unit vectors, for 30,624 finite evaluations and zero coarse passes. The two refinement tiers tested the top-ranked branch within each operator (29) and the top 12 remaining branches. None passed. All solver and forward gates were unchanged.

The best gate improved slightly over 412, from `1.545559` to `1.543350`, for operator `(6,.5,6)`, paired quark signs `(+,-)` and orientation `+1`. The first held-out quark residual binds at `1.543350`; heavy mixing is independently above its cap by the ratio `1.190264`; the shared gate is approximately 1. The refitted and independently replayed class 102 positive control passed at `0.991228`. This confirms coverage of the discrete representatives and documents a finite failure at one target, not exclusion of the continuous operator charts or the class.

Reproduce with `python experiments/2026-12-11-iter415/catalogue_onset.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter415/output-catalogue-onset.json).
