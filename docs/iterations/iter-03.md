# Iteration 3 plan (2026-12-06): remove the leaks, test configurations, molecules

Branch `iter-03`. Rules written before the runs.

| Node | Rule | Gate |
|---|---|---|
| 3N1 leak-free nuclei | closure = a gap >= c x median gap (levels with cumulative N <= 140); c = 3 fixed now, c = 2 and 4 reported as sensitivity, no k given. Scan the same (kappa, mu) grid. | some grid point gives exactly the real seven at c = 3 |
| 3N2 configurations | score the full Madelung configuration (not only multiplicity) against the experimental valence configuration for Z = 1..36 (exceptions known: Cr, Cu) | report the count; pass if >= 33/36; exceptions listed |
| 3N3 exponent null | null: random 3-4 symbols from the registry, the unique dimensionally consistent monomial (nullspace of dimension 1), exponents normalised to y^1. Compare the share of integer/half-integer exponents and the share equal to +-1 with the corpus | reported; is the corpus vocabulary distinguishable from dimensional structure alone? |
| 3N4 molecules | homonuclear diatomics Li2..Ne2, valence MO filling (pi before sigma for B2, C2, N2), Hund in degenerate pi; predict bond order and paramagnetism | pass if bond order and magnetism both right for all 8 |
