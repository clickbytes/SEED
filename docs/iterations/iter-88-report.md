# Iteration 88 report (2026-12-06)

Plan: [`iter-88.md`](iter-88.md). Output: `experiments/2026-12-06-iter88/output-iter88.txt`. Probe 127. Corpus: 8 new Lagrangians written by me, with the conserved quantities fixed in the plan.

| part | result |
|---|---|
| generalised coordinates (double pendulum, rotating hoop, spherical pendulum, central potential in spherical coordinates, CM and relative two-body) | recall 8 of 8, 0 unexpected |
| controls (symmetry broken by an added term) | 0 of 8 still reported |
| Cartesian rotation test (isotropic potential, `k x y`, Landau gauge with trap) | 3 of 3 as predicted; controls 0 of 2 still reported |

All predictions held, no corrections needed. Same limits as iterations 70-72: translations of a coordinate and of time, and rotations in the plane with total-derivative extension; the corpus is mine and written with the answer in view; it checks the instrument and says nothing about whether nature has the structure. Lead 9 (symmetry of laws against symmetry of solutions) needs states and solutions, not Lagrangians alone, and is not covered.

## Next

```mermaid
graph TD
  I88([iter 88: Noether finder 8/8 and 3/3 on new Lagrangians]) --> I89[89 node 11: the tree of limits between theories across all runs]
```
