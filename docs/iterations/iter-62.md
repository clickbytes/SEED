# Iteration 62 plan (2026-12-06): regime parameters and natural scales

Every theory is valid in a regime set by a small dimensionless parameter: v/c, h nu / (k T), q V/(k T), G M/(c^2 r). Question: in the 120 formulas, are the dimensionless parameters that actually appear in the non-monomial parts (arguments of exp, sin, cos and similar, and the non-numeric term of a sum with a pure number, such as the `v**2/c**2` of `1 - v**2/c**2`) built with a fundamental constant (c, h or hbar, k_B, epsilon, G) more often than a dimensionless combination chosen at random from the same formula's own variables? Written before the run.

**Real parameters:** the maximal dimensionless sub-expressions found in those positions, checked dimensionless with the assigned dimensions.
**Candidate pool, per formula:** all dimensionless monomials of its variables (output excluded) with exponents in {-2, -1, 1, 2} on any subset of at most 4 variables, not a power of a single variable pair already counted twice (all distinct exponent vectors up to overall sign).
**Statistic:** the number of real parameters containing at least one constant. **Null:** for each real parameter, draw one candidate at random from its own formula's pool; 5,000 draws of the whole set; compare the count.
**Gate:** the real count above the null's 97.5th percentile. Report the real parameters by type (ratio to c, to a thermal energy, other) and the number of formulas with none.
