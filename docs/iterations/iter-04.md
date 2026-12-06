# Iteration 4 plan (2026-12-06): where does the level order come from?

Branch `iter-04`. Rules written before runs.

| Node | Rule | Gate |
|---|---|---|
| 4Q1 level order | order subshells by n + alpha*l (one parameter); report the interval of alpha that gives exactly the Madelung order for all subshells with n <= 7, l <= 3, and the share of [0, 2] | reported; non-empty interval = the order is a one-parameter family |
| 4Q2 Woods-Saxon | neutron levels in a Woods-Saxon well, A = 208, V0 = 44 MeV, r0 = 1.27 fm, a = 0.67 fm (literature values, not fitted), spin-orbit strength C scanned over [0, 40] MeV fm^2. Closures = gaps >= 3 x median gap among bound levels; no count supplied | gate: some C gives exactly {2, 8, 20, 28, 50, 82, 126} |
| 4Q3 like-for-like | null monomials drawn with the same number of exponents per equation as the corpus; compare the +-1 and integer/half-integer shares | reported |
| 4Q4 negatives | one table of every negative and withdrawn result: `docs/negatives.md` | exists, linked from README |
