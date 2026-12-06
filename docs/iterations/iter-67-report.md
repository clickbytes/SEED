# Iteration 67 report (2026-12-06)

Plan: [`iter-67.md`](iter-67.md). Output: `experiments/2026-12-06-iter67/output-iter67.txt`. Probe 110.

| p (share of leaves redrawn) | null mean | 95% interval | real 21 above the 97.5th percentile |
|---|---:|---|---|
| 0.25 | 8.9 | [6, 14] | yes |
| 0.5 | 9.2 | [5, 13] | yes |
| 0.75 | 9.0 | [5, 13] | yes |
| 1.0 | 9.4 | [5, 13] | yes |

Gate (above at p = 0.5): **met**.

## Reading

- The expected dose-response (null rising from 21 at p = 0 toward 9 at p = 1) did **not** appear: the null is already at about 9 when only a quarter of the leaves are redrawn. The reason is mechanical: most of these formulas have few leaves, so redrawing one is enough to break a swap symmetry. The null is therefore a step, not a curve, and a "gentler" null of this kind does not exist for these formulas; the conclusion of iteration 66 is unchanged (21 against about 9) and no stronger.
- About 9 formulas are symmetric after almost any redrawing: these are formulas where the symmetry is forced by the form (a sum of like terms, a distance), which the real count also contains. So of the 21, roughly 12 are above that baseline.

## Next

```mermaid
graph TD
  I67([iter 67: null is a step; 21 vs 9 stands]) --> I68[68 scaling symmetry: homogeneity of degree k under rescaling one variable]
  I68 --> I69[69 final consolidation and the owner graph]
```
