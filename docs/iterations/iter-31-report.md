# Iteration 31 report (2026-12-06)

Plan: [`iter-31.md`](iter-31.md). Output: `experiments/2026-12-06-iter31/output-iter31.txt`. Probe 078. Data: xraydb K-alpha1, extended to Z = 12..80.

| window | best s | best p | rms | textbook (1, 2) rms | textbook / best |
|---|---:|---:|---:|---:|---:|
| 12-30 | 0.36 | 2.065 | 0.041% | 0.330% | 8.0 |
| 31-45 | 0.03 | 2.095 | 0.036% | 0.487% | 13.6 |
| 46-60 | 0.02 | 2.135 | 0.060% | 0.801% | 13.3 |
| 61-80 | 0.00 | 2.225 | 0.136% | 1.622% | 11.9 |

Registered prediction (p changes by more than 0.05 AND textbook above 10x the best rms in every window): **violated**. The p drift part holds (+0.160 from first to last window); the second part fails in the first window (8.0, below 10). Note this ratio is textbook rms over best rms, not over rounding noise as in iteration 30 (there it was 310 x noise vs 39 x noise, same 8 x ratio).

## Reading

- No single exponent covers the table: the best p rises monotonically with Z (2.065, 2.095, 2.135, 2.225), and the best shift falls to the edge of its grid (0 for Z >= 46), which means the free-shift power law is being stretched to absorb relativistic effects. The p values for the heavier windows are therefore fit parameters of a misspecified form, not exponents with meaning; the shift hitting 0 is the warning sign.
- Corrects a possible reading of iterations 21 and 30: the "p = 2.065" holds for Z = 12..30 only. It is not a property of Moseley's law in general.
- Next test, not run: add a relativistic term and see whether p returns to 2.

## Next

```mermaid
graph TD
  I31([iter 31]) --> A[32 Moseley with a relativistic correction term: does p return to 2 for Z up to 80]
  I31 --> B[32 K-beta and L-alpha lines]
  I31 --> C[owner decisions 1-3]
```
