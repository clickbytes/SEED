# Iteration 8 plan (2026-12-06): rows 55-86, and a recall curve for the meter

Branch `iter-08`. Rules written before the runs. Smoke check done first (new rule from iter 7): the sign rule gives a drop at Z = 7 -> 8 (N -> O) and no drop at Z = 8 -> 9; the meter's size-3 search reproduces a planted 3-leaf value measured to 1e-6.

| Node | Rule | Gate |
|---|---|---|
| 8U2 frozen rule, rows 6 and part of 7 | iter-6 rule (unchanged) on the first ionisation energy, transitions Z = 54..85 -> 55..86, sourced table. Known weak spot: lanthanides (4f) | >= 80% and above the 95th percentile of random drops |
| 8U3 meter recall curve | plant 20 values of 3-leaf formulas (random from the enumerated 3-leaf level, value in 0.3..300), simulate a measurement with relative error u in {1e-2, 1e-3, 1e-4, 1e-5, 1e-6}, run `calibrate` (1,000 nulls, 4 leaves). Detection = corrected p < 0.05; also run 40 random log-uniform targets at each u as false alarms | report detection and false alarms per u; claim "usable" only at u where detection >= 80% and false alarms <= 5% |
| 8U5 +-1 excess, unique shapes | repeat the iter-4 exponent comparison counting each distinct shape (skeleton) once | report |
