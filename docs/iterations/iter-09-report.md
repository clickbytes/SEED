# Iteration 9 report (2026-12-06)

Plan: [`iter-09.md`](iter-09.md). Output: `experiments/2026-12-06-iter9/output-iter9.txt`. Probe 050.

Setup: 38 dimensionless CODATA 2022 ratios in [1.2, 5000], 28 after removing numerical duplicates (a ratio and its reciprocal count once); numerology meter, 4 leaves (194,650 four-leaf values near the targets), 1,000 nulls each.

## Result

- **Prediction partly violated.** Written beforehand: at most 5% of targets with relative uncertainty <= 1e-6 would have corrected p < 0.05, and none p < 0.001. Observed: 4 of 22 (18%) below 0.05; smallest p = 0.004 (none below 0.001). Four hits in 22 tests where about one is expected has a naive binomial probability of 2.2%, but the targets are not independent (the masses of p, n, d, t, helion are related physically).
- **None of the four hits is a match.** The formula's error against the measured value, in units of the measurement uncertainty: deuteron-proton mass ratio `2 - 3/pi^7` is 9e4 sigma off; electron-proton `6*pi^5` 1e6 sigma; triton magnetic moment `(2+pi)^(2/3)` 90 sigma; neutron-electron moment `2 + (8/3)^7` 10 sigma. Across all 28 targets the median distance of the closest formula is 1e3 sigma; six targets have a closest formula within 3 sigma (not inspected one by one; the tau ratios, with relative uncertainty near 7e-5, are among the candidates, where the evidence budget is too small to mean anything).
- **Why the small p-values anyway.** The deuteron-proton ratio, 1.99901, is near 2 because m_d = m_p + m_n - B, with B/m_p about 0.0024 and the neutron-proton mass excess adding 0.0014: a known nuclear-physics reason, not a formula. The meter's null draws targets uniformly in a +-20% window and gives no credit for targets sitting next to a small integer, where four-leaf formulas are denser. Near-integer targets (1.999, 2.979 close to 3) have therefore an optimistic p. This is a defect of the meter, now recorded.

## Verdict

No dimensionless CODATA ratio is reproduced by a four-leaf formula within its uncertainty. This is a (qualified) negative at precisions of 1e-7 and better, where the recall curve (probe 048) shows the meter would have found a planted formula 100% of the time. It is the cleanest numerology negative in the project: the instrument could have found one and did not.

## Defect list

1. Meter null does not account for near-integer or near-simple-fraction targets. Fix: draw nulls with the same distance to the nearest small integer ("matched" null), as for the smooth data in iteration 1.
2. The meter flags formulas by closeness, not by consistency with the uncertainty; adding a hard rule (error <= 3 sigma, else the formula is not a candidate) removes all four hits.

## Next

```mermaid
graph TD
  I9([iter 9 done]) --> W1[10W1 meter v2: near-integer matched null and a sigma rule; rerun probes 048 and 050]
  I9 --> W2[10W2 same scan on other dimensionless numbers: SM parameters from the ledger, with their precision]
  I9 --> W3[10W3 combinations: products and quotients of two CODATA ratios as targets, to test whether relations between constants exist]
  I9 --> W4[10W4 PR and docs: close the first-pass numerology direction]
  W1 --> G{recall curve unchanged, no hits}
  W2 --> R10[iteration 10 report, PR]
  W3 --> R10
  G --> R10
  W4 --> R10
```
