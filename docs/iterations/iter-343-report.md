# Iteration 343 · twelve multistarts for one fixed observation triple

Status: complete

All **12 of 12** predeclared Halton starts across the log cutoff range and six-decade scalar range converged at 400 event-aware steps, as did the separate known-root control. There were no failed starts or active bounds at these attained endpoints. All 13 solutions form one cluster at the registered (10^{-6}) maximum log-coordinate tolerance. The 800-step refinement gives cutoff (8.923846×10^{18}) GeV and scalar threshold (1.025315×10^6) GeV. Its largest absolute restored residual is (5.03×10^{-16}), and it preserves the common heavy mass through the natural threshold.

The local residual Jacobian has 2-norm condition number **13.90** in the predefined residual units and log input coordinates. The practically vanishing cutoff partial of λ in this calculation is compatible with βλ vanishing at the fitted endpoint. The remaining matrix terms still give a nonsingular local inverse for this numerical witness. The finite multistart run found no distinct root for this held-out triple. Starting points do not constitute a cover of the continuous domain, and this result provides no certificate of global uniqueness.

Reproduce with `python experiments/2026-12-11-iter343/multistart.py`. [Full output](../../experiments/2026-12-11-iter343/output-multistart.txt).
