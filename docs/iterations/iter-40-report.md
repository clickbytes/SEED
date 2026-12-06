# Iteration 40 report (2026-12-06)

Plan: [`iter-40.md`](iter-40.md). Output: `experiments/2026-12-06-iter40/output-iter40.txt`. Probe 086.

Fit on Z = 20..50, predict Z = 51..80 with frozen parameters (out-of-sample rms of ln E):

| line | relativistic model | free power law |
|---|---:|---:|
| K-alpha1 | 0.505% (s 0.86, b 1.9e-05) | 2.592% |
| K-beta1 | 0.102% (s 1.34, b 2.1e-05) | 1.979% |

Gate (relativistic below 0.3% and below the power law, both lines): **fail** on the 0.3% condition for K-alpha1 (0.505%); K-beta1 passes it; the relativistic model beats the power law on both lines by a factor of 5 to 20.

## Reading

- The extra term extrapolates: a model fitted below Z = 50 predicts Z = 51..80 within 0.1 to 0.5%, where the free power law misses by 2 to 2.6%. This is the first out-of-sample result in the Moseley thread, and it favours the fixed-exponent model clearly, though not to the registered 0.3% for K-alpha1.
- The fitted b of the training halves (1.9e-05, 2.1e-05) stays in the range found over the whole table, as expected from iteration 37.
- The gate threshold of 0.3% was chosen without a reference value, which is why K-beta1 passes and K-alpha1 does not by a factor of 1.7; recorded as a failure, not adjusted.
- Still one compilation; the first-order content (Z^2 with one correction) is textbook relativistic physics, so this is a check of the fitting family's behaviour and not a new law.

## Next

```mermaid
graph TD
  I40([iter 40]) --> P1[41 same extrapolation in the other direction: train on 51..80, predict 20..50]
  I40 --> P2[41 primary table]
  I40 --> P3[owner decisions 1-3]
```
