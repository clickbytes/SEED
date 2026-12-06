# Iteration 41 report (2026-12-06)

Plan: [`iter-41.md`](iter-41.md). Output: `experiments/2026-12-06-iter41/output-iter41.txt`. Probe 087.

Train Z = 51..80, predict Z = 20..50 (out-of-sample rms of ln E):

| line | relativistic model | free power law |
|---|---:|---:|
| K-alpha1 | 1.508% (s 0.00, b 2.6e-05) | 5.120% |
| K-beta1 | 1.059% (s 0.88, b 2.4e-05) | 3.984% |

Gate (relativistic below 0.5% on both lines and below the power law): **fail**; the model is 3 to 4 times better than the power law but 2 to 3 times above the 0.5% threshold.

## Reading

- Backward extrapolation is worse than forward (1.0-1.5% against 0.1-0.5%), as expected from the plan: the heavy-element data constrain the low-Z screening shift badly (the K-alpha1 fit puts s at the grid edge 0). The relativistic model remains clearly better than the power law in both directions.
- The fitted b stays at 2.4-2.6e-05 for training on the heavy half, 1.9-2.1e-05 on the light half: a drift of about 25%, in line with the "within 25%" statement of iteration 38.
- Verdict for the thread: the fixed-exponent-plus-extra-term family extrapolates better than the free power law in both directions, but not to the 0.3-0.5% levels pre-registered. Both gates failed and are recorded. No further Moseley iterations without a primary table.

## Next

```mermaid
graph TD
  I41([iter 41]) --> Q1[42 close the Moseley thread: primary table or stop]
  I41 --> Q2[42 owner decisions 1-3]
```
