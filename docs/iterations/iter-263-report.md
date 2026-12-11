# Iteration 263 · finite-step robustness of two intermediate roots

Status: complete

The preserved 800-step roots were reproduced from their saved starts. At the lower endpoint midpoint, the spread in fitted κ, Yukawa and heavy mass across 800, 1600 and 3200 RK steps was 0.02597%, 0.00945% and 0.01890%. At the middle endpoint it was 0.02689%, 0.00877% and 0.01753%. The previous 16.65% heavy-mass difference from interpolation at the lower midpoint exceeds the observed step spread by about 881 times. Even at the middle endpoint the corresponding ratio is about 18. The preserved trajectory routine classified the minimum at the endpoint in all six runs.

The RK checks retain the same threshold prescription and the same Newton solver. The finite-step spread tests stability of the observed interpolation failure and does not bound higher-order or physical uncertainty.

Reproduce with `python experiments/2026-12-11-iter263/step_check.py`. [Full output](../../experiments/2026-12-11-iter263/output-steps.txt).
