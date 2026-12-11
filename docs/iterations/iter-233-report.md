# Iteration 233 · catalogue search for the full midpoint target

Status: complete

All 104 remaining combinations outside the main operator class were screened at exact matching for alignment 120. There were 212,992 evaluations, 22 original-gate passes and zero full midpoint hits. Six distinct operator classes received two local refinements each and none passed the full target.

The closest refined feasible alternative was (6, 2/3, 9/2), signs (+,+), with gate 0.9999263 and mass 2.7203216 meV. Its largest normalized residual was 279.6784, set by the mass shortfall. In the initial screen the closest result from the same class had a largest normalized residual of 372.3123. The second feasible family after refinement was (3,1/2,3/2), with largest residual 288.7690. The saved 224 control with (3,9/2,1/6) had a largest residual of only 1.752407, also set by mass, after independently reproducing the physical observables and gate. The 102 positive control passed.

The run supports keeping the main class first in the local search. No upper mass bound or exclusion for an alternative class follows from these finite screens and refinements.

Reproduce with `python experiments/2026-12-11-iter233/alternatives.py`. [Full output](../../experiments/2026-12-11-iter233/output-alternatives.json).
