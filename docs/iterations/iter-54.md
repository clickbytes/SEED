# Iteration 54 plan (2026-12-06): form-level pieces

Iteration 53 found no transfer of name-level pieces. Question: do **shape-level** pieces (every variable replaced by one placeholder, numbers and operators kept, so `1 - v**2/c**2` and `1 - x**2/y**2` are one piece) transfer from the 100 to the 20 bonus formulas? Written before the run.

**Representation:** each formula as a tree of (operator-with-arity, sorted children); every symbol becomes `S`, numbers keep their value. **Dictionary:** greedy as before (entries of at least 4 nodes, net saving).

**Null:** within each corpus, the operator labels of internal nodes of equal arity are shuffled across the whole corpus (shapes, leaf counts and the multiset of operators kept; structure destroyed). 100 runs. For transfer, the dictionary learned on the real 100 is applied to the shuffled 20.

**Gates:** (1) shape-level dictionary on the 100: saved nodes above the null's 97.5th percentile. (2) Transfer: nodes saved on the real 20 above the shuffled-20 null's 97.5th percentile. Report the pieces that transfer.
