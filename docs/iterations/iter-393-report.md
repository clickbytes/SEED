# Iteration 393 / Probe 432 — charged/quark completion at upper-phase witnesses

Status: complete

Both registered `(+,+)` kinematic targets admit verified class 102 completions but neither yielded a verified class 120 completion. The targets were taken unchanged from 391, so both obey the JUNO and intersected atmospheric scalar windows with common `|Mee|=3 meV`. The 289 solver retained all original gates, with branch-matched warm starts from 342 and the explicit same-positive intrinsic phase projector from 335.

| Phase | Class 102 best gate | Class 120 best gate | Class 120 shared gate | Class 120 heavy/cap |
| --- | ---: | ---: | ---: | ---: |
| 260.2° | 0.991228 | 1.551376 | 1.010426 | 1.172597 |
| 260.15° (interior) | 0.947368 | 1.551745 | 1.011988 | 1.173079 |

The gate threshold is 1. The first held-out quark residual is the binding component in both best class 120 trials, and the heavy cap independently fails. Each target used 12 starts and returned four verified class 102 trials. Those eight trials were replayed with the independent 310 invariant calculation at the prescribed splitting normalization. No matched full pair was available for a cross-class equality check. These finite failures do not exclude class 120 at the tested targets or in their neighborhood.

Reproduce with `python experiments/2026-12-11-iter393/complete_upper_phase.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter393/output-complete-upper-phase.json).
