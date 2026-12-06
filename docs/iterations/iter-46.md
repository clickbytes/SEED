# Iteration 46 plan (2026-12-06): layer 1 (units) on the independent corpus

Null written before any count. Corpus: the 100 Feynman equations (`seed.feynman`).

**Quantity:** for each equation, the number k of independent dimensionless groups among its variables and output (k = n - rank of the dimension matrix); an equation is *unit-fixed* when k = 1.

**Null (vocabulary):** for each equation, draw a random set of the same size from the pool of all distinct (variable name, dimension) pairs of the corpus, 200 draws per equation; count k the same way. The comparison statistic is the share of k = 1 among sets with k >= 1 (a set with k = 0 admits no law).

**Readings:** (a) as given, constants (G, c, h, k_B, epsilon) as variables; (b) constants set to 1 (their dimensions identified, removed from the count); (c) either reading without the 6 equations whose free quantities were taken dimensionless (`feynman.FREE`).

**Prediction (from iteration 44):** the real share is within 5 percentage points of the null share in every reading, i.e. the corpus's unit-fixed share describes its vocabulary and not its laws. Gate for "law-specific content in layer 1": real share above the null 97.5th percentile of the corpus-level share, in reading (a) and (b).
