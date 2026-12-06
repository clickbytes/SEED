# Iteration 31 plan (2026-12-06): does the Moseley exponent drift with Z?

Branch `iter-31`. Rules written before the run. Data: `data/xray/kalpha-energies.json` extended to Z = 12..80 (xraydb).

| Node | Rule | Gate |
|---|---|---|
| 31W2 | free-shift fit (s in [0, 4], p in [1.8, 2.6]) on K-alpha1 in windows Z = 12-30, 31-45, 46-60, 61-80; also the textbook-like p = 2 shift in each window | prediction: the best p changes by more than 0.05 between the first and last window (no single exponent covers the table), and the textbook (1, 2) stays above 10 x the best rms in every window |
