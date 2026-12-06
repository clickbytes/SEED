# Iteration 51 plan (2026-12-06): a dimension-typed dictionary

Question: does using the units of the quantities (layer 1) reveal sharing that matching variable names misses? Written before the run.

**Typed formulas:** each non-constant variable is replaced by its named dimension plus an ordinal among the variables of the same dimension in that equation (by sorted name), e.g. v and u of the Lorentz factor become the same symbol `vel_1`. The physical constants {G, c, h, kb, epsilon} keep their names. Everything else follows iteration 48 (greedy dictionary, entries of at least 4 nodes, 100 null runs).

**Null:** each equation's variables are redrawn as (name, dimension) pairs from the corpus pool in proportion to use, then typed by the drawn dimensions. The null therefore keeps shapes and popularity and breaks the link between a formula's shape and the dimensions that make it homogeneous.

**Gates (both):** (1) typed bits saved above the typed null's 97.5th percentile; (2) typed bits saved larger than the name-based 826 bits of iteration 48 on the same 100 formulas, i.e. dimensions reveal additional sharing. Report the entries that merge across names.
