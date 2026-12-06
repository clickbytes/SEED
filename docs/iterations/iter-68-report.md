# Iteration 68 report (2026-12-06)

Plan: [`iter-68.md`](iter-68.md). Output: `experiments/2026-12-06-iter68/output-iter68.txt`. Probe 111. A first run crashed on a NaN in a shuffled formula; a finiteness guard was added (no change to the real count) and the script rerun.

| | real | null mean, 95% interval |
|---|---:|---|
| formulas with at least one power-law variable | 92 of 120 | 84.8 [81, 90] |
| (formula, variable) pairs | 223 | 204.4 [194, 215] |

Gate (formulas above the null's 97.5th percentile): **met** (92 above 90), by a small margin.

Exponents of the 223 pairs: 1 (134), -1 (42), 2 (21), -2 (14), 1/2 and -1/2 (2 each), 4 (2), -3 (2), -5 (3), 3/2 (1). Linear, inverse, quadratic and inverse-square account for 211 of 223 (95%).

## Reading

- About three quarters of formulas are pure power laws in at least one variable, mostly with exponent plus or minus 1 or 2. This is a known and simple property of physical laws (proportionalities and inverse-square laws); against the null it is a small excess (92 against 85), because shuffling leaves of same dimension also preserves much of the product-and-ratio structure. The distribution of exponents (95% in {1, -1, 2, -2}) is the informative part and agrees with F002's finding that the integers in laws are small.
- No claim beyond that: not a new symmetry, and the excess over the null is modest.

## Next

```mermaid
graph TD
  I68([iter 68: power laws in one variable are the norm; exponents are 1, -1, 2, -2]) --> I69[69 final consolidation, F007 on structural symmetries (exchange and scaling), owner graph]
```
