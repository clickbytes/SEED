# Iteration 9 plan (2026-12-06): the meter on every dimensionless CODATA ratio

Branch `iter-09`. Rules written before the run.

| Node | Rule | Gate |
|---|---|---|
| 9V1 | Take every CODATA 2022 row with unit "1" whose name contains "ratio" or equals alpha-type dimensionless constants; use v if v >= 1 else 1/v; keep values in [1.2, 5000]; drop duplicates (relative difference < 1e-6). Run the meter (4 leaves, 1,000 nulls) with the CODATA uncertainty. Prediction written now: at most 5% of the targets with relative uncertainty <= 1e-6 have corrected p < 0.05 (the false-alarm rate), and none has p < 0.001 | report how many are below 0.05, and list them with the formula; any hit goes to confirm mode (probe protocol), not into prose as a finding |
