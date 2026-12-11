# Iteration 299 · local onset of the shared-spectrum curve

Status: complete

The local trial that did not find a passing 120 result was at r=0.02962155761719. The neighboring successful test at r=0.02962158203125 yielded an independently forward-checked 120 completion and at least one independently forward-checked 102 completion. The bracket width is 2.45×10⁻⁸. The shared point has δ=255.773990219°, Δm²₃₁=0.002510674775 eV² and Δm²₂₁=0.0000743701588 eV². It lies inside each of the four sampled marginal splitting rectangles.

The unsuccessful endpoint is a miss of this search, not an exclusion. The procedure does not certify local monotonicity or the first globally feasible point.

Reproduce with `python experiments/2026-12-11-iter299/refine.py`. [Full output](../../experiments/2026-12-11-iter299/output-bracket.txt).
