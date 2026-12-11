# Iteration 359 · local signs of the portal and cutoff responses

Status: complete

At fixed light/heavy masses, the centered implicit log-portal slopes at the seven decade nodes are positive, decreasing from 0.03159488 at (10^3) GeV to 0.00409105 at (10^9) GeV. The slope at (10^6) GeV, near the fixed portal target, is 0.01225753. The smallest sampled portal slope is well above the numerical changes from resolution and difference-width controls. At all three 1600-step controls, the implicit and independent re-solved centered slopes agree to (9.77×10^{-10}) or better in each component.

The cutoff has a different profile. Its pointwise log slope at (10^3) GeV is **−0.00070389**, independently recovered at both grid resolutions and by the direct refit. At the six higher sampled nodes the cutoff slopes are positive, starting at +0.00150466. Thus the positive decade secants of the cutoff do not establish positive pointwise slopes. Since the centered low-end calculation looks infinitesimally beyond the scalar boundary, an interior turning location still requires a separate scan.

Positive portal slopes at these discrete nodes corroborate the observed single crossing. A certificate would need uniform nonsingularity of the residual Jacobian and verified positive portal slopes over entire cells of a continuous connected branch, checks for additional branches, and opposite endpoint signs relative to the portal target. The present finite derivatives supply none of those uniform bounds.

Reproduce with `python experiments/2026-12-11-iter359/profile_derivatives.py`. [Full output](../../experiments/2026-12-11-iter359/output-derivatives.txt).
