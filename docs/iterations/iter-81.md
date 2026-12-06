# Iteration 81 plan (2026-12-06): census of every pi in both corpora, by rules written first

Iteration 80 looked at 20 monomials. Here every product node that directly contains a power of pi, in all 286 formulas (monomial or not), is classified by rules fixed now:

- **G, geometric:** pi^(+-1), and (q, |p_L|) in {(2,1), (1,2), (4,2), (4/3,3), (4,1)} with the sign of p_L equal to the sign of the pi power; q is the rational coefficient of the node (inverted when pi is in the denominator), p_L the summed exponent of pure-length variables in the node. (4,1) was post hoc in iteration 80 and is registered here in advance.
- **C, cycle:** pi^(+-1), q = 2, not G, and the node holds a variable whose dimension is a pure power of time (time, frequency) or Planck's constant h (h/2pi).
- **N, normalisation:** pi to a half-integer power (Gaussian and similar).
- **P2:** |power of pi| >= 2.
- **O:** anything else.

Reported: counts per class and corpus, with the O and P2 nodes listed. **Test:** among pi^(+-1) nodes, association between the coefficient class (q = 2, q = 4, other) and the companion class (|p_L| = 2; |p_L| = 1; no length but time/frequency/h; none of these), chi-square statistic against 10,000 permutations of q across nodes. Gate: permutation p below 0.025. If geometry is what places the coefficients, 4 goes with squared lengths and 2 with first powers and with cycles.
