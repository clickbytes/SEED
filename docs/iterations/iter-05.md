# Iteration 5 plan (2026-12-06): a prediction nobody tuned, and the 28

Branch `iter-05`. Rules written before runs.

| Node | Rule | Gate |
|---|---|---|
| 5R1 ionisation drops | The filling operator (Madelung + Hund, no parameters) predicts where the first ionisation energy falls from Z to Z+1: when the new electron starts a new subshell, or starts pairing in a subshell. Compare with the measured first ionisation energies Z = 1..36 (recalled from standard tables, +-0.01 eV, flagged as recalled, source to be verified). Baseline: random drops with the same rate | report hits, misses, false predictions; pass if accuracy >= 85% and above the baseline's 95th percentile |
| 5R2 Woods-Saxon, 3 parameters | scan C in 0..40 (21 points), r0 in {1.20, 1.27, 1.30}, a in {0.60, 0.67, 0.70}, relative gap 3 x median | report any exact set; if none, the best overlap |
