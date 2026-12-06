# Iteration 23 report (2026-12-06)

Plan: [`iter-23.md`](iter-23.md). Output: `experiments/2026-12-06-iter23/output-iter23.txt`, `output-iter23-pooled.txt`. Probes 071-072.

| Test | Transitions | Accuracy | Baseline (mean, 95th pct) | Gate |
|---|---:|---:|---|---|
| actinide row, Z = 86..103 | 18 | 78% | 59%, 72% | **fail** (80% not reached), but above the 95th percentile |
| pooled Z = 54..103 (iteration 8 plus this) | 50 | 72% | 61%, 70% | not a registered gate |

Errors: Th->Pa (90->91), Np->Pu (93->94) and Pu->Am (94->95) are real drops the rule misses, Am->Cm (95->96) is a drop it predicts and the data do not show. These are f-block transitions where the 5f/6d competition and half-filled 5f stabilise the configuration, which the Madelung filling does not capture.

## Reading

- **Beyond Z = 54 the sign rule is at the edge of chance**: pooled accuracy 72% against a 95th percentile of 70%. The corrected statement for the summary is "content demonstrated for Z <= 54; marginal and below the pre-registered gate beyond", replacing "none demonstrated". The rule has not been tuned for the f-block and the data on the heaviest elements are partly estimates on the source page.
- Every registered test of this rule outside its fitting region has missed its gate (iterations 6, 8, 23), by 2 to 11 points; every test inside it passed. That pattern is what a rule fitted to its region looks like, whatever its physics.

## Next

```mermaid
graph TD
  I23([iter 23 done]) --> L1[24L1 a rule with fewer fitted decisions: pairing counts only for p subshells, no new-subshell clause; pre-register on Z = 55..103]
  I23 --> L2[24L2 source primary ionisation data for Z > 86]
  I23 --> L3[24L3 operator corpus D11 pilot]
  I23 --> L4[24L4 owner decision checkpoint]
```
