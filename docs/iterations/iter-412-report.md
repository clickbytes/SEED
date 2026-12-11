# Iteration 412 / Probe 451 — charged/quark tests at same-sign onset

Status: complete

Class 102 passes at both preregistered near-onset `(+,+)` targets. Class 120 did not pass at either target, so no complete pair was found. Both are independently replayed 3 meV kinematic roots inside both atmospheric scalar windows and the JUNO solar window. The nearby target was the first feasible registered grid point, at phase `259.38°`, `r=.03008`, `s13²=.02136`, `Δm²3ℓ=.00245403921418 eV²` and `Δm²21=.000073817499563 eV²`.

| Target phase | Best 102 gate | Best 120 gate | 120 shared gate | 120 heavy/cap |
| --- | ---: | ---: | ---: | ---: |
| 259.3468090223° | 0.991228 | 1.545559 | ≈1.000000 | 1.171169 |
| 259.38° | 0.982456 | 1.545937 | ≈1.000000 | 1.171352 |

Each target uses all 12 registered start branches and yields four verified class 102 trials with independent invariant replay. The best feasible 102 trials are limited by the shared gate. For the best 120 trials, the first held-out quark residual binds and the heavy cap independently fails. The shared gate sits approximately at the boundary, unlike 393 where it was modestly above threshold. Finite noncompletion does not imply a class 120 exclusion.

Replay detail. The 398 archived solar-angle field was calculated immediately before setting the kinematic grid's phase. Updating the angle from its own target phase gives `s12²=.30619871112844` for the padded target, a difference of about `9.7e−11` from the saved field. Both values are retained in the 412 output. The 398 masses and splittings already use the correct phase and are unchanged, as are all fit gates.

Reproduce with `python experiments/2026-12-11-iter412/charge_onset.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter412/output-charge-onset.json).
