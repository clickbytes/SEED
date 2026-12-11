# Iteration 346 · scalar-axis profile at fixed light and heavy masses

Status: complete

All 18 continuation roots pass the natural-threshold and endpoint checks across the two numerical resolutions. There are no missed or boundary-limited roots in the recorded profile. The largest absolute endpoint residual is (3.47×10^{-16}), and doubling the base steps changes any recorded cutoff or portal by at most (2.09×10^{-9}) relatively.

Increasing the scalar threshold from (10^3) to (10^9) GeV increases the fitted κ from 0.05698291 to 0.06913868 and the fitted cutoff from (8.795015×10^{18}) to (9.222380×10^{18}) GeV at 800 steps. Every adjacent finite log slope of κ is positive and the slopes fall from 0.02691958 to 0.00510469. The fixed portal target from 343 is bracketed just once, between (10^6) and (1.051271×10^6) GeV at both resolutions. The directly verified scalar (1.025315×10^6) GeV lies inside that interval.

This continuation supports a single sampled crossing along the branch, complementing the 12-start inverse in 343. It does not exclude other branches or unsampled reversals, or prove monotonicity on the full scalar interval.

Reproduce with `python experiments/2026-12-11-iter346/scalar_profile.py`. [Full output](../../experiments/2026-12-11-iter346/output-profile.txt).
