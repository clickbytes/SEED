# Iteration 425 · finite-angle rank-two eμ contrast bound

Status: complete

Across all 4,096 outward tiles of the registered common-input rectangle, the rank-two pair with opposite electron interference signs has eμ modulus gap at least 2.9945 meV, rounded downward. This extends a conditional contrast beyond the two fixed mixing anchors used for the rank-three stress tests.

The identity in 363 gives squared gap magnitude 4 m2 m3 |Im E Im Rμ| because common ee fixes Re E and the signs of Im E are opposite. In the standard orientation Im Rμ = −(c12 c23 s23)/(s12 s13) sin δ. Throughout the specified phase interval its sine magnitude exceeds 0.96, using the elementary quadratic lower bound on cosine within 16° of 270°. Unitarity gives an upper bound on the sum of the two eμ moduli, which converts the squared-modulus difference to the desired modulus contrast. Thirty-eight direct archive comparisons also exceed the bound as numerical consistency checks.

The condition on the signs is essential. This arithmetic neither proves that original SEED variants realize these inputs nor extends the independent phase-branch certificates outside their registered domain. The finite ee window is a mathematical stress test, not an experimental error statement.

Reproduce with `python experiments/2026-12-11-iter425/rank_two_bound.py`. [Full output](../../experiments/2026-12-11-iter425/output-rank-two.txt).
