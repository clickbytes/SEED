# Iteration 35 report (2026-12-06)

Plan: [`iter-35.md`](iter-35.md). Output: `experiments/2026-12-06-iter35/output-iter35.txt`. Probe 082. Data: xraydb L-alpha1 (initial level L3), Z = 40..80, 41 points.

| model | rms | s | other |
|---|---:|---:|---|
| p = 2 with relativistic term | 0.075% | 6.15 | b = 6.75e-06 |
| free power law | 0.056% | 4.10 | p = 2.12 |

Gate (b within a factor of 3 of the K-line value 2.2e-05): **fail**. b / 2.2e-05 = 0.31, just outside the allowed range. The relativistic model is also slightly worse than the free power law here.

## Reading

- The coefficient does not transfer unchanged from K lines to the L line; it is about three times smaller, in the direction the plan said was plausible (n = 2 shells are less relativistic) but the plan made no quantitative prediction, and 0.31 against a 1/3 limit is a marginal miss with a coarse single-line fit (shift 6.15 is strongly correlated with b).
- This narrows iteration 34: the "one coefficient" reading holds between K-alpha1 and K-beta1 (both 1s-hole lines) and does not extend to the L line. Nothing here supports a universal coefficient, and the alpha^2 ratio remains untested.
- Same compilation (xraydb) again; the next informative step is the L-beta lines and a primary table.

## Next

```mermaid
graph TD
  I35([iter 35]) --> J1[36 L-beta1 with the same model: does it agree with L-alpha1 (same hole) rather than with K]
  I35 --> J2[36 primary-source line table]
  I35 --> J3[owner decisions 1-3]
```
