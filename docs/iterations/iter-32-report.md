# Iteration 32 report (2026-12-06)

Plan: [`iter-32.md`](iter-32.md). Output: `experiments/2026-12-06-iter32/output-iter32.txt`. Probe 079.

| window | power law (s, p) rms | p = 2 with relativistic term (s, b) rms |
|---|---:|---:|
| 12-30 | 0.045% | 0.100% |
| 31-45 | 0.039% | 0.007% |
| 46-60 | 0.062% | 0.011% |
| 61-80 | 0.138% | 0.054% |
| 12-80 | 0.932% | 0.170% |

Gate (relativistic model lower AND below 0.1% over Z = 12..80): **fail** on the second condition (0.170%); the first holds (0.170% against 0.932%).

## Reading

- With the exponent fixed at 2 and one extra term, the fit over the whole range is 5.5 times better than the free-exponent power law, and the heavier windows improve by a factor of 3 to 5 or more; the drift of p in iteration 31 is therefore compatible with a relativistic correction rather than a changing exponent.
- **Defect of this run**: every fitted b equals 2.0e-05, the second grid point (the grid is 0, 2e-5, 4e-5, ...), so b is poorly resolved and the optimum lies between 0 and 4e-5; the reported rms values are upper bounds for the model. The first window is worse than the power law (0.100% against 0.045%) probably for the same reason (the best b there is below the grid step). The shift s also differs between windows (0.8 to 1.7), so the model is not a single law either.
- Conclusion kept modest: relativistic-type correction is a better description than a drifting exponent, with the fit not refined. A refined grid is the first item of the next iteration.

## Next

```mermaid
graph TD
  I32([iter 32]) --> F1[33 refine the b grid and fit all windows with one shared b; test whether b is consistent with (alpha)^2 scaling]
  I32 --> F2[33 owner decisions 1-3]
```
