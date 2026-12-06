# Iteration 12 plan (2026-12-06): look-elsewhere for Koide, fraction-matched null

Branch `iter-12`. Rules written before the runs. Smoke check: Koide Q computed from CODATA is 0.666660 (iteration 11); `match_rational` leaves 40.87 untouched (it is not within 0.002 of p/q, q <= 9).

| Node | Rule | Gate |
|---|---|---|
| 12Y1 fraction-matched null | `calibrate(match_rational=True)`: a target within 0.002 of p/q (q <= 9) gets nulls at the same absolute offset from random fractions with the same q. Rerun the 22 precise ratios and the 28 pairwise forms | report; prediction: (mu_p/mu_N)^2 = 7.799996 (near 39/5) loses significance (p > 0.05) |
| 12Y2 Koide look-elsewhere | family: Q(a, b) = sum m^a / (sum m^b)^(a/b) for (a, b) in {(1, 1/2), (1, 1/3), (2, 1), (2, 1/2), (1/2, 1/4), (3, 1)}; target set: all fractions p/q with q <= 9 inside the observed range of Q for hierarchical triples. Draw random triples (m_e = 1, m_mu/m_e log-uniform in [100, 400], m_tau/m_e log-uniform in [1500, 6000]), 200,000 of them. Count the share of triples where any family member is within 9.2e-6 (relative) of any listed fraction | report the share (chance of a Koide-like coincidence among relations of this family); prediction: between 0.2% and 5% |
