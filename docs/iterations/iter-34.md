# Iteration 34 plan (2026-12-06): does the relativistic coefficient transfer to K-beta1?

Rules written before the run (K-beta1 energies from xraydb added to `data/xray/kalpha-energies.json`). K-beta needs Z >= 20 in this table to be a clean 3p->1s line, so the fit range is Z = 20..80. Model E = A (Z-s)^2 (1 + b (Z-s)^2) as in iteration 33, b log grid, s in [0, 5] (K-beta screening differs, so s is free). For K-alpha1 the same range is fitted too.

Gate: the fitted b of K-beta1 is within a factor of 1.5 of the K-alpha1 b on the same range, and both are within a factor of 3 of the iteration 33 value 2.2e-05. If not, the "one relativistic coefficient" reading is not supported across lines. No reading of b relative to alpha^2 is made either way.
