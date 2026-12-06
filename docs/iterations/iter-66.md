# Iteration 66 plan (2026-12-06): exchange symmetry of the formulas

Layer 3b starter. Question: in the 120 Feynman and bonus formulas, how many contain a pair of variables whose swap leaves the expression unchanged (exact symbolic equality after simplification), and is that more than in formulas with the same structure but random variable roles? Written before the run.

**Real:** count formulas with at least one invariant swap among variables of the same assigned dimension (swapping variables of different dimensions is excluded: it changes the units).
**Null:** shuffle which variable name sits at each leaf position by permuting the names within each formula (random bijection of its own variables, applied to the leaves independently per occurrence is NOT used; a single bijection keeps structure and so also keeps swap symmetry, so it is not a null). Instead: for each formula, replace each leaf occurrence of variable x by a variable drawn at random from the formula's variables of the same dimension (occurrence-level shuffle, 200 runs). This destroys symmetry created by structure and keeps dimension.
**Gate:** real count above the null 97.5th percentile. Report which formulas are symmetric (expected: sums of two like terms, products, gravitation m1 m2, Coulomb q1 q2, reduced mass).
