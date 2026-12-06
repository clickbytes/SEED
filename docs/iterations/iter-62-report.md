# Iteration 62 report (2026-12-06)

Plan: [`iter-62.md`](iter-62.md). Output: `experiments/2026-12-06-iter62/output-iter62.txt`. Probe 107. Corpus: the 120 Feynman and bonus formulas.

Regime parameters found: 65 in 60 of the 120 formulas (arguments of exp, sin, cos and similar, and the non-numeric term of a sum with a number). By type: 16 are built with c (`v^2/c^2`, `u v/c^2`), 8 with k_B (`E/(k_B T)` type), 1 with h, 1 with another constant, 39 with no constant (angles, the Gaussian `theta^2/sigma^2`, refraction `n sin(theta)`).

| reading | parameters | with a constant | null mean (95% interval) | above the 97.5th percentile |
|---|---:|---:|---|---|
| (a) all parameters (registered) | 65 | 26 (40%) | 23.0 (35%) [20, 26] | **no** (26 is the interval's upper end, not above) |
| (b) ratios of at least two symbols (post hoc) | 43 | 26 (60%) | 22.4 (52%) [20, 25] | yes (26 above 25) |

Gate (registered reading (a)): **not met**.

## Reading

- The regime parameters of these formulas contain a fundamental constant at about the rate chance gives (40% against 35%); reading (b), added after (a) to exclude single dimensionless variables such as angles, has them at 60% against 52%, a small excess that appears only after the exclusion and is not claimed as a result.
- What the list shows without a test: the parameters that carry physics are few in kind: `v/c` (16), a ratio of an energy to `k_B T` (8), a ratio built from `h`, and then the non-constant ones (angles; Gaussian width; `n alpha` in the polarisation formulas). Regimes in this corpus are set mostly by relativistic and thermal scales, which is textbook but is now counted: 24 of 43 ratio parameters are `v/c`-type or thermal.
- Together with iterations 47-48 this says what the repeated structure of the corpus is made of: a few regime parameters (`v/c`, `E/kT`) inside a few forms (the Lorentz factor, the Boltzmann and Planck factors). It does not say that regimes are special among dimensionless combinations.

## Next

```mermaid
graph TD
  I62([iter 62: regime parameters are mostly v/c and E/kT; excess over chance only post hoc]) --> I63[63 consolidation: findings F005/F006 text, summary for the owner, memory, graph]
  I63 --> I64[64 the pieces by regime: which pieces of the dictionary are functions of one regime parameter]
```
