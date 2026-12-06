# Iteration 37 plan (2026-12-06): how well is b determined? Subsample control for iteration 34

Rules written before the run. For K-alpha1 and K-beta1 (Z = 20..80), 30 random half-subsets of the Z values; refit s and b (log grid of 100 points, s in [0, 3]) in each. Report the 5th to 95th percentile range of b per line. Gate: the b range of each line is within a factor of 2 (max/min), otherwise the agreement of the two K lines in iteration 34 is within the noise of the fit, not a finding.
