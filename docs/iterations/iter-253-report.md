# Iteration 253 · nonzero tolerance box around central alignment 120

Status: complete

Both alignment-120 kinematic branches remain disjoint from [2.999, 3.001] meV throughout **one quarter of all four original angular half-widths**, over the full original ratio interval. The certified outward ranges are [2.934629989675, 2.998468101995] and [3.444484379452, 3.517102551233] meV. The three prescribed narrower boxes also passed. Larger fractions were outside this test.

The test uses eight angular subdivisions and 1,024 closed ratio cells per subdivision. The central 105° trig values use exact radicals. The small additional angle is bounded by the cubic sin remainder and the quadratic cos bound. The E17 expression is increasing in the solar squared sine in every box, since cosδ is negative, the solar squared sine is below one half, and the term sin²θ23−cos²θ23 sin²θ13 is positive. Directed interval tests safely tighten the enclosing solar range. The fixed rank-two alignment, fixed normalization and charged 1–2 rotation assumptions of 252 still apply. The test encloses the kinematic sets and does not depend on the success of any charged-sector optimizer.

Reproduce with `python experiments/2026-12-11-iter253/angle_box.py`. [Full output](../../experiments/2026-12-11-iter253/output-angle-box.txt).
