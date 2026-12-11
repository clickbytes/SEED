# Iteration 205 · fixed-witness Majorana checks

Status: complete

For the shared (6,2/3,9/2) operator, the selected exact matching witnesses in the second CP half-circle give 3.149–3.170 meV for alignment 102 and 2.473–2.496 meV for alignment 120. Recomputing these points from their physical inputs used the existing matrix-element mass evaluator. [Iteration 204](iter-204-report.md) supplies a separate Takagi check on selected witnesses.

The independent fixed-input phase scan of earlier witnesses reached 3.077–3.162 meV for 102 and 2.454–2.824 meV for 120 on the second half-circle, after applying the existing gate. These are local results. The alternative equal-Gaussian midpoint illustration requires approximately 5.64% relative error per observation for a 3σ difference at the selected exact-match midpoints. It is not a band-edge or experimental-likelihood result. [Detailed notes and sensitivity sources](../../experiments/2026-12-11-iter205/REPORT.md).

Reproduce with `python experiments/2026-12-11-iter205/majorana_sensitivity.py`. [Full output](../../experiments/2026-12-11-iter205/results.json).
