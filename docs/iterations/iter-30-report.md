# Iteration 30 report (2026-12-06)

Plan: [`iter-30.md`](iter-30.md). Output: `experiments/2026-12-06-iter30/output-iter30.txt`. Probe 077. Data: `data/xray/kalpha-energies.json` (xraydb 4.6.2: Elam, Ravel and Sieber line tables; installed outside the project environment).

| energy definition | best (s, p) | rms | textbook (1, 2) | recalled-data pair (0.31, 2.07) |
|---|---|---:|---:|---:|
| K-alpha1 | (0.36, 2.065) | 0.041% | 0.330% (310 x rounding noise) | 0.050% |
| intensity-weighted K-alpha | (0.355, 2.065) | 0.042% | 0.340% (320 x) | 0.049% |

With p fixed at 2 the best shift is 0.93 (K-alpha1) or 0.93 (weighted), the textbook-like value.

**Replication holds**: with sourced values the best exponent is again 2.065 (registered range 2.04 to 2.10) and the textbook pair is far above 10 x noise (310 x). The recalled values of iteration 21 gave (0.31, 2.07); the shift moves from 0.31 to 0.36, the exponent barely.

## Reading

- The recalled values were good: the free-shift result does not depend on my memory of the table, so the earlier worry about unsourced data is resolved for this probe. The flag on the recalled values is replaced by this source.
- The best fit still sits at about 39 x the rounding noise, i.e. the free-shift power law is not an exact description either (screening varies with Z and relativistic and multi-electron terms enter); the textbook pair is simply a worse approximation (310 x). Neither (1, 2) nor (0.36, 2.065) should be read as a derived constant.
- This is a single data type with a 19-element range; elements beyond Z = 30 would show larger relativistic effects. Not tested.
- The quark-mass and ionisation-energy files remain secondary sources.

## Next

```mermaid
graph TD
  I30([iter 30]) --> W1[31 same profile for K-beta and for L-alpha lines: does the exponent change in the way Moseley's screening picture predicts]
  I30 --> W2[31 extend to Z = 31..60 where relativistic corrections grow: does p drift upwards]
  I30 --> W3[31 xraydb for other tables: ionisation energies by shell as a primary-like source]
  W1 --> R31[iteration 31 report]
  W2 --> R31
  W3 --> R31
```
