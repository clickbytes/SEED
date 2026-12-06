# Iteration 49 plan (2026-12-06): is the sharing only duplication? Independent templates

A mechanical stand-in for "independent laws", with no subjective derivation judgements, written before the run.

**Template classes:** two formulas are in one class when they are identical after replacing every variable by one placeholder (same operators, same numbers, same shape); keep one representative per class (the first in file order). **Subsumed formulas:** a formula is dropped when every non-leaf sub-expression it contains (with variable names) also occurs in some other formula that is kept (nothing in it is its own).

**Readings:** (A) representatives of template classes; (B) A, then with subsumed formulas dropped.

**Test:** the iteration-48 dictionary (entries of at least 4 nodes; popularity-preserving relabelling null, 100 runs) on each reduced set. **Gate:** bits saved above the null's 97.5th percentile in both readings. If it fails in (B), the sharing is carried by formulas that contain nothing of their own, i.e. is derivation-like duplication.

Report the number of formulas left in each reading.
