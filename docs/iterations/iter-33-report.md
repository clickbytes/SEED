# Iteration 33 report (2026-12-06)

Plan: [`iter-33.md`](iter-33.md). Output: `experiments/2026-12-06-iter33/output-iter33.txt`. Probe 080.

| window | rms | s | b |
|---|---:|---:|---:|
| 12-30 | 0.064% | 0.74 | 3.0e-05 |
| 31-45 | 0.006% | 0.80 | 2.0e-05 |
| 46-60 | 0.005% | 0.50 | 2.3e-05 |
| 61-80 | 0.017% | 0.00 | 2.6e-05 |
| 12-80 | 0.106% | 0.78 | 2.2e-05 |

Gate, part 1 (full-range rms below 0.1%): **fail, narrowly** (0.106%). Part 2 (per-window b within a factor 3): **pass** (max/min = 1.5).

## Reading

- With the grid fixed the per-window b values agree (2.0 to 3.0e-05), so one relativistic-type coefficient describes all four windows, and the full-range rms falls from 0.93% (free power law) to 0.106% with the exponent fixed at 2. The drift of p in iteration 31 is largely absorbed by the extra term. Window 12-30 is still better with the pure power law (0.045%), and the shift s is not constant (0.0 to 0.8), so this is a fit family and not a derived law.
- Observation, not tested: the fitted b is about 0.4 of alpha^2 (alpha^2 = 5.3e-5). The ratio was noticed after the fit and no hypothesis about it was registered; it needs a pre-registered test (for example, does b/alpha^2 stay near one value across independent line series?) before any reading. With two free shape parameters and window-dependent s, a rough match to a small physical constant is not evidence.
- The iteration 32 grid defect is resolved by this iteration; the earlier numbers stay in the record.

## Next

```mermaid
graph TD
  I33([iter 33]) --> G1[34 pre-registered: b/alpha^2 for K-beta and L-alpha series; one value or none]
  I33 --> G2[34 final summary and owner decisions]
```
