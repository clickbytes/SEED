# Iteration 52 plan (2026-12-06): the same pipeline on a second corpus

A second independent source was not available quickly (the 20 bonus equations of the same authors are only in a table that would need parsing; too few formulas for a compression statistic). So the pipeline is run on the repository's own 166 equations as a second, **non-independent** corpus (a replication of the measurement, not of the independence), and on its two halves (frozen split: train 113 / held-out 53) to see whether the saving shows up in data the dictionary was not shaped by. Written before the run.

**Measure and null:** as iteration 48 reading (b) (greedy dictionary, entries of at least 4 nodes, popularity-preserving relabelling, 100 runs). Formulas: the right-hand sides of the corpus equations. Constants stay named (they are registered symbols in this corpus).

**Gate:** real bits saved above the null's 97.5th percentile in the whole corpus and in the held-out half taken alone. Also compute the saving as a fraction of description bits to compare with the Feynman set (9.3%).

**Check (cross-corpus transfer):** the dictionary learned on the Feynman set (its 11 entries, as patterns up to variable names) is applied to the own corpus without learning anything new; report how many of its right-hand sides contain at least one entry (Lorentz factor, Planck factor, ...). Null: same count for relabelled formulas.
