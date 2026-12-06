# Iteration 48 plan (2026-12-06): a dictionary of shared pieces, in bits

Builds on iteration 47. Null and gate written first.

**Measure:** description length in bits of the 100 formulas as token sequences (tree nodes, preorder; every operator, variable name and number is a token). Cost = tokens x log2(A), A = number of distinct token types in the encoding. A greedy dictionary (repeatedly pick the sub-expression with the largest net token saving (size - 1)(count - 1) - 1, replace all its occurrences by a new token, pay for its definition once) is run until no net saving is left. Bits saved = bits(no dictionary) - bits(final dictionary encoding), with A growing by one per entry.

**Null:** the same procedure on 100 popularity-preserving relabellings of the corpus (names redrawn as in iteration 47).

**Gate:** real bits saved above the null's 97.5th percentile, and the first 3 dictionary entries all attributable to known principles. Report the number of entries chosen, the bits saved in absolute terms and as a fraction.
