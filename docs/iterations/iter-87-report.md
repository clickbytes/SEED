# Iteration 87 report (2026-12-06)

Plan: [`iter-87.md`](iter-87.md). Output: `experiments/2026-12-06-iter87/output-iter87.txt`. Probe 126. Set: 22 formulas written by me from textbook electromagnetism, gravity and mechanics; **not independent** of the project.

1. Homogeneity: 22 of 22 pass (dimensions written beside each formula).
2. Pi census with the rules of iteration 81: 13 pi nodes. Classified geometric (G): 6 (line charge, point charge, line current, cylindrical capacitor, spherical capacitor, Gauss sphere area) = 46%. Other (O): 7: the ring and the interior of the uniform sphere (several lengths in one node, no single exponent), the Gauss cylinder area (`2 pi r L`, two lengths), the plane gravity `2 pi G sigma`, and the three periods (spring, Kepler, pendulum: the `2 pi` is a full cycle of a period, but no time-like variable stands in the node, as in iteration 81). Gate (at least 51% as in iteration 81): **not met** by count (46%; 6 of 11 = 55% if the two multi-length nodes are called not eligible, a reading chosen after the run).
3. Source-dimension prediction (written first): point source (3D) `4 pi` with `r^-2` (holds: point charge); line source (2D) `2 pi` with `r^-1` (holds: line charge, line current); plane source (1D) no length: electric field `sigma/(2 eps)` has no pi (holds), gravity `2 pi G sigma` carries `2 pi` (holds). Four of four source types follow the prediction.

## Reading

- The new set contains what the first corpora lacked, a line and a plane source, and the geometric coefficient follows the dimension of the source: sphere `4 pi r^-2`, circle `2 pi r^-1`, plane no length, with `pi` only where the constant is unrationalised (gravity) or the rationalisation puts it in (`2 pi` in `1/(2 pi eps)`). That is a rule for a geometric `n`-dependence: coefficient `2/ (area of unit sphere in n dims)` with `4 pi` (n = 3), `2 pi` (n = 2), `2` (n = 1). It is the textbook Gauss law in n dimensions; nothing new for physics.
- As a count test the new set did not reach the previous level of 51%; it is also a set I wrote with this question in mind, so I do not count it as support, only as an illustration that fits.

## Next

```mermaid
graph TD
  I87([iter 87: line/plane sources follow 4 pi, 2 pi, 2; count 46%]) --> I88[88 node 9: new Lagrangians for the Noether finder, with predictions]
  I88 --> I89[89 node 11: the tree of limits across all sets: parent-child links as a list]
```
