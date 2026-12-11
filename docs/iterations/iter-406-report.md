# Iteration 406 · phase-only separation without ee

Status: complete

Without an ee condition, the free lightest phase allows an eμ modulus in a circle's full radial interval at each inherited phase. At each anchor the massive-resultant extrema are computed from the arc endpoints and any contained cosine stationary points. Over a common lightest mass from zero to 5 meV, the difference between the minimum massive resultant for 120 and the maximum for 102 is Lipschitz with constant less than 0.373. The sum of the two radii grows with slope at least 0.6637. Consequently the signed lower bound obtained by subtracting both radii is decreasing, and its minimum is at 5 meV.

That conservative lower bound is negative at both anchors (−1.948 and −1.720 meV), so the argument does not prove separation without ee. This is compatible with the positive conditioned result of 402. No common ee or full matrix is imposed here.

Reproduce with `python experiments/2026-12-11-iter406/phase_only.py`. [Full output](../../experiments/2026-12-11-iter406/output-phase-only.txt).
