# Iteration 14 plan (2026-12-06): two historical laws as positive controls on real data

Branch `iter-14`. Rules written before the runs. Smoke check: the search on exact data y = n^(3/2) over the planet semi-axes returns that shape (done in the first run, noise-free).

| Node | Rule | Gate |
|---|---|---|
| 14A1 Kepler | variable = semi-major axis a (AU) of Mercury..Uranus (7 planets), y = period (years), scale mode, leaves {n, 1..4}, <= 5 leaves, matched null (monotone), 300 nulls. Neptune (30.07 AU, 164.8 y) held out | pass if best shape equals n^(3/2) (same vector) with p < 0.01 and the held-out Neptune error < 1% |
| 14A2 Moseley | variable = Z of Mg..Zn (Z = 12..30, 19 elements), y = K-alpha energy in keV (values recalled from standard tables to about 0.1%, **not yet sourced**), affine mode excluded, scale mode on y; leaves {n, 1..4}, <= 5 leaves, matched null | report the best shape and its deviations; expected shape (n-1)^2 does not hold exactly (screening constant is not exactly 1), so the gate is: best shape is within 3% of the data for all 19 points and p < 0.01 |
