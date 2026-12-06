# Iteration 47 plan (2026-12-06): shared sub-structure as description length, on the independent corpus

Null written before the count.

**Measure (a proper version of the dropped "ZIP" idea):** write the 100 formulas as expression trees. Tree size = total number of non-leaf nodes over all equations. Dictionary size = number of distinct non-leaf subexpressions (identical up to the variable names as written). Compression ratio = 1 - dictionary / tree size: the fraction of nodes that repeat a node seen before. Distinct subexpression = same operator structure *and* same variable names.

**Null (relabelling):** keep every tree shape and replace the variable names of each equation by a random injective choice from the corpus-wide vocabulary of variable names (200 relabellings). This keeps tree shapes, equation sizes and the vocabulary and destroys which quantities appear together. Sharing that survives the null is sharing of *shape*; sharing above the null is sharing of *named structure* (the same quantities combined in the same way across laws).

**Readings:** (a) all non-leaf subtrees; (b) excluding subtrees whose symbols are all physical constants {G, c, h, kb, epsilon} and numbers (h/(2 pi), 4 pi epsilon, c^2 repeat trivially as conventions).

**Gate:** real compression above the null's 97.5th percentile in reading (b) means the corpus shares named sub-structure beyond its tree shapes and vocabulary. The top shared subexpressions are then listed and each attributed to a known principle or convention, or marked unexplained.
