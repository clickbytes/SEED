# Iteration 16 plan (2026-12-06): a free shift for approximate laws; do the scripts still run?

Branch `iter-16`. Rules written before the runs.

| Node | Rule | Gate |
|---|---|---|
| 16C1 | fit E = A (Z - s)^p on the 19 K-alpha energies by least squares in log space (A, s, p free), grid search over s in [0, 3] step 0.01 and p in [1, 3] step 0.01 with A solved analytically. Report s, p, rms; a bootstrap (1,000 resamples of the residual) for s and p; and the same two-parameter family on Kepler (s, p; A free) | pass: s in [0.5, 1.5] and p in [1.8, 2.2] for Moseley; for Kepler s within 0.1 of 0 and p within 0.05 of 1.5 |
| 16C2 | run all experiment scripts through `seed experiments run` (clean process each), record exit codes and time | list of passes and failures; failures are fixed or listed |
