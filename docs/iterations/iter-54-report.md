# Iteration 54 report (2026-12-06)

Plan: [`iter-54.md`](iter-54.md). Output: `experiments/2026-12-06-iter54/output-iter54.txt`. Probe 100.

Formulas as trees with every variable replaced by one placeholder `S` (numbers and operators kept). Null: operator labels shuffled among nodes of equal arity across the corpus.

| test | real | null (100 runs) | result |
|---|---:|---|---|
| (1) shape-level dictionary on the 100: nodes saved | 261 of 1,257 (20.8%), 19 entries | 107 [79, 136] | above the 97.5th percentile: **met** |
| (2) transfer of the 19 entries to the 20 bonus formulas (488 nodes): nodes saved | 24 | 1.8 [0, 10] | above the 97.5th percentile: **met** |

Top shape-level pieces: the Lorentz-factor shape `(1 - S^2/S^2)^(-1/2)` (8 uses); the difference `S - S` (10); the Planck-factor shape (3); products and ratios of quantities; sums of three squares; `1/(1 - S/S)`.

## What transfers

Only three small pieces: the difference of two quantities (`S - S`, 2 uses), a ratio times a quantity (`S/S * S`, 2 uses) and a difference of squares (`S^2 - S^2`, 1 use): 24 nodes in total. The physics-shaped pieces (the Lorentz-factor shape, the Planck factor) do not occur in the bonus formulas in the forms learned.

## Reading

- Both registered gates are met, but the transfer is carried entirely by **generic algebraic idioms** (differences, ratios, differences of squares), which any set of formulas shares; the shuffled null breaks these because it also scrambles the operators. A null that keeps the idioms and breaks only the physics (not available here) would very likely absorb the transfer. Gate 2 should be read as "the corpora share ordinary algebra", not as sharing of physical structure.
- The within-source result of iteration 48 holds at shape level as well (20.8% of the nodes), with the physics-shaped pieces on top of the idioms.
- Net status of F005: within-source sharing is solid; cross-source transfer exists only for algebraic idioms. The question "are there pieces that cross books and are not algebra" is open and needs a larger second source than 20 formulas.

## Next

```mermaid
graph TD
  I54([iter 54: only algebraic idioms transfer]) --> I55[55 a null that keeps the idioms: shuffle the leaves' roles instead of the operators]
  I54 --> I56[56 layer 2: invariances as operators]
```
