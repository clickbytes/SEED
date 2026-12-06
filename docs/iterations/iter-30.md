# Iteration 30 plan (2026-12-06): Moseley profile with sourced K-alpha energies

Branch `iter-30`. Rules written before the run; note that the recalled-value result was already known, so this is a replication with better data, not a blind test. Data: `data/xray/kalpha-energies.json` (xraydb 4.6.2: Elam/Ravel/Sieber tables).

| Node | Rule | Gate |
|---|---|---|
| 30S1 | profile of E = A (Z - s)^p for Z = 12..30 with (a) K-alpha1 energies and (b) the intensity-weighted mean of K-alpha1 and K-alpha2; rounding noise = half a unit of the last tabulated digit (0.05 eV) / sqrt 3; report the best (s, p), rms / noise, and the textbook (1, 2) and the recalled-data pair (0.31, 2.07) | replication holds if the best p is within 2.04..2.10 for both energy definitions and (1, 2) stays above 10x noise |
