# Iteration 21 report (2026-12-06)

> **Update (iteration 30):** the K-alpha values used below were recalled; the result replicates with xraydb-tabulated energies (best p = 2.065, s about 0.36; textbook pair 310 x noise). See [iter-30-report.md](iter-30-report.md).

Plan: [`iter-21.md`](iter-21.md). Output: `experiments/2026-12-06-iter21/output-iter21.txt`. Probe 068.

## Result: the iteration-16 statement "s and p are degenerate" is retracted

Profile of the free-shift fit E = A (Z - s)^p on the 19 K-alpha energies (values recalled, unsourced; rounding noise of 4-digit data: rms 0.011%):

| p | best s | rms | rms / rounding noise |
|---:|---:|---:|---:|
| 2.00 | 0.93 | 0.25% | 23.6 |
| 2.04 | 0.58 | 0.10% | 9.7 |
| **2.06** | **0.40** | **0.034%** | **3.2** |
| 2.08 | 0.22 | 0.046% | 4.3 |
| 2.12 | 0.00 | 0.44% | 41 |

- Along the valley, s and p are strongly correlated (s falls from 0.93 to 0.22 while p rises from 2.00 to 2.08), but the data are precise enough to pick a point on it: the residual varies by a factor of 10 along the valley, with a sharp minimum near p = 2.06 to 2.07, s = 0.3 to 0.4. The textbook pair (s = 1, p = 2) is **23.6 times the rounding noise**, not within it.
- So the registered gate result (fail) stands, and its interpretation changes: the data, taken at face value, **exclude** the textbook values and prefer p = 2.07, s = 0.31. Whether that is a property of K-alpha lines or of values recalled from memory cannot be settled here (they could contain errors of 0.1% in single entries). The claim "the same data support both" in the iteration-16 report was wrong and carries an erratum banner now.
- The earlier bootstrap interval (0.31 to 0.31) was not wrong in being narrow, it was just reported without the profile that explains it.

## Next

```mermaid
graph TD
  I21([iter 21 done]) --> J1[22J1 source K-alpha energies from a primary table: replace recalled values, rerun the profile]
  I21 --> J2[22J2 same profile on Kepler to confirm that p = 1.5, s = 0 is a sharp minimum]
  I21 --> J3[22J3 wrap up the hour: final state, graph of next iterations for the owner]
  J1 --> G{p = 2.07, s = 0.31 survive sourced data}
  G --> J4[22J4 physical reading: screening and relativistic correction in K-alpha, literature check]
```
