# Iteration 37 report (2026-12-06)

Plan: [`iter-37.md`](iter-37.md). Output: `experiments/2026-12-06-iter37/output-iter37.txt`. Probe 084.

30 random half-subsets of Z = 20..80 per line:

| line | b 5th..95th percentile | ratio |
|---|---|---:|
| K-alpha1 | 2.21e-05 .. 2.21e-05 | 1.00 |
| K-beta1 | 2.10e-05 .. 2.21e-05 | 1.05 |

Gate (each range within a factor of 2): **pass**.

## Reading

- b is tightly determined by these data: halving the points moves it by at most one grid step (this grid has 100 points over four decades, steps of about 10%). The agreement of the two K lines in iteration 34 is therefore not within the noise of the fit; it exceeds the resolution of the method.
- Limit: the K-alpha1 range is a single grid point in all 30 subsets, so the true spread is below the grid step and not measured; a finer grid would be needed to say how far below. Together with iterations 35-36 (L lines differ by factors of 0.31 and 2.1 from the K value), the established statement is: "the K-alpha1 and K-beta1 lines share b within about 10%; the L lines do not".
- Everything here uses one compilation (xraydb). The consistent agreement of two lines of the same hole type may reflect how that compilation computes or tabulates them (for instance, a common theoretical correction), which only a primary table can separate.

## Next

```mermaid
graph TD
  I37([iter 37]) --> M1[38 primary-source K-line table, then repeat 34 and 37]
  I37 --> M2[38 theory-side prediction of b per line, to be compared before looking]
  I37 --> M3[owner decisions 1-3]
```
