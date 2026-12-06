# Iteration 41 plan (2026-12-06): reverse extrapolation of the K-line model

Rules written before the run. Train on Z = 51..80, predict Z = 20..50 (frozen parameters), relativistic model against free power law, K-alpha1 and K-beta1, same grids as iteration 40. Gate (set from the iteration 40 outcome, 0.5%): relativistic out-of-sample rms below 0.5% on both lines and below the power law. Expectation: weaker, because the heavy-element training range pins the low-Z shift poorly.
