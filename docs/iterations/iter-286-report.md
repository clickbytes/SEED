# Iteration 286 · invert the charged Gram matrix before fitting quarks

Status: complete

Four full 102 witnesses pass with the required charged projector, whereas none of the 120 cases passes in the finite scan and local Powell fits. The closest 120 loss is 1.0001465717 at threshold 1. The inverse uses a positive Gram congruence, with the two-by-two square root formed from its trace and the analytic determinant to avoid cancellation in the small eigenvalue. The final script validates the projector and relative charged singular-value ratio before checking the gates.

The failing margin is small, so the 120 result motivates a constrained epigraph refinement rather than an exclusion claim.

Reproduce with `python experiments/2026-12-11-iter286/invert_charged.py`. [Full output](../../experiments/2026-12-11-iter286/output-inverse.txt).
