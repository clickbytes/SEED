# Iteration 17 report (2026-12-06)

Plan: [`iter-17.md`](iter-17.md). Output: `experiments/2026-12-06-iter17/output-iter17.txt`. Probe 063. Also: the roadmap statuses were brought up to date (rows 3, 6, 7, 8, 11).

## 17D5: description length against maximum error, planted laws (12 shapes x 10 repeats)

| noise | strict recall, max error | strict recall, MDL | longer-than-true shape picked (max error) | (MDL) |
|---:|---:|---:|---:|---:|
| 1e-3 | 74% | **92%** | 26% | 0% |
| 1e-2 | 42% | **71%** | 57% | 1% |
| 3e-2 | 13% | **23%** | 87% | 1% |

**Gate passed**: MDL recall is at least the max-error recall at every noise level, and the "overfit with a longer shape" failure nearly disappears.

## What this does and does not say

- It is the largest single improvement to the law search found in the project: strict recall at noise 1e-3 goes from 74% to 92% (the 80% recall target registered in iteration 1 is now met under the strict metric, but under a different ranking than was registered, so P3 stays recorded as failed).
- **The comparison is generous to MDL.** The planted shapes have 2 to 4 leaves and the leaf cost prefers short shapes, so the generator and the prior agree. For true laws that are long (5 or more leaves) the leaf penalty would hurt; this was not tested. Moseley, whose best description needed more than the textbook's leaves, is the real-data example where the MDL prior favoured a 4-leaf interpolant over the 3-leaf textbook shape (iteration 15).
- `fit.search(..., mode="mdl")` is added with a test. The p-value in that mode compares the best description length of the data with the best of nulls of the same size; it was not calibrated separately here.

## Next

```mermaid
graph TD
  I17([iter 17 done]) --> E1[18E1 MDL with a long-law control: plant 5-leaf shapes and measure the loss]
  I17 --> E2[18E2 calibrate the MDL null: false-alarm rate on random monotone data]
  I17 --> E3[18E3 final documentation pass and release tag v0.2: summary, verdicts, README]
  I17 --> E4[18E4 owner checkpoint refresh]
  E1 --> R18[iteration 18 report, PR]
  E2 --> R18
  E3 --> R18
  E4 --> R18
```
