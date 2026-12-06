# Iteration 34 report (2026-12-06)

Plan: [`iter-34.md`](iter-34.md). Output: `experiments/2026-12-06-iter34/output-iter34.txt`. Probe 081. Data: xraydb K-alpha1 and K-beta1, Z = 20..80.

| line | rms | s | b |
|---|---:|---:|---:|
| K-alpha1 | 0.095% | 0.76 | 2.15e-05 |
| K-beta1 | 0.043% | 1.32 | 2.15e-05 |

Gate (b within 1.5 of each other, both within 3 of 2.2e-05): **pass**; the ratio is 1.00.

## Reading

- The same coefficient fits two different lines, with different screening shifts (0.76 and 1.32): one relativistic-type coefficient across lines, as registered. This is a consistency result for the fit family, not a derivation.
- **Resolution limit**: the b grid is logarithmic with 200 points over four decades, so neighbouring points differ by about 4.7%. Both lines landing on the same grid point means they agree within roughly one grid step (about 5%), not to three digits; the "1.00" ratio should not be read as more than that.
- Both lines come from the same compilation (xraydb) and the same Z range, and the fit has three parameters per line (A, s, b) for 61 points; independent data (other series such as L lines, or a primary table) would be the real test. The relation of b to alpha^2 (about 0.4) remains untested and unclaimed.

## Next

```mermaid
graph TD
  I34([iter 34]) --> H1[35 L-alpha series with the same model: does b stay near 2.2e-05]
  I34 --> H2[35 primary-source K-line table to replace xraydb]
  I34 --> H3[owner decisions 1-3]
```
