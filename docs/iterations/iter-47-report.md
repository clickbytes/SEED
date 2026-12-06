# Iteration 47 report (2026-12-06)

Plan: [`iter-47.md`](iter-47.md) (measure, nulls and gate written before the run). Output: `experiments/2026-12-06-iter47/output-iter47.txt`. Probe 093. Corpus: the 100 Feynman formulas.

Compression = share of non-leaf expression nodes that repeat a node seen earlier (same operator structure and same variable names).

| reading | real | null 1: uniform relabelling (mean, 95% interval) | null 2: popularity-preserving relabelling (mean, 95% interval) |
|---|---:|---|---|
| (a) all non-leaf subtrees (477 nodes, 307 distinct) | 0.356 | 0.135 [0.122, 0.149], z = +28 | 0.182 [0.164, 0.201], z = +18 |
| (b) constants-only subtrees excluded (395 nodes, 291 distinct) | 0.263 | 0.090 [0.074, 0.111], z = +20 | 0.115 [0.096, 0.136], z = +14 |

Gate (above the null's 97.5th percentile in reading (b)): **met**, against both nulls. The second null was added after the first run, because a uniform draw of names ignores that some quantities (v, m, T) are simply used by many laws; it is the stricter one and the result survives it.

## What is shared (reading (b), the repeated subexpressions)

| repeated | times | known principle or convention |
|---|---:|---|
| `1/T` (inside `1/(k_B T)`) | 12 | Boltzmann factor: energy over thermal energy |
| `v**2` | 7 | kinetic quadratic form; Lorentz-factor argument |
| `1/sqrt(1 - v**2/c**2)` and its parts | 6 | Lorentz factor (special relativity) |
| `cos(theta)`, `sin(theta)` | 6, 4 | projection of a vector (rotation symmetry) |
| `1/d`, `1/m`, `r**(-2)` | 6, 5, 4 | scale in the denominator; inverse square from three-dimensional flux (Gauss) |
| `omega**2`, `Ef**2` | 4, 4 | quadratic energy of a coordinate |

All attributable by hand to known principles (relativity, thermal equilibrium, rotation, Gauss, quadratic energies); nothing unexplained.

## Reading

- On an independent corpus the formulas share named sub-structure far beyond what tree shapes and quantity popularity give. This is the first positive, controlled result in the line of work, and it points at the right level: *sub-expressions*, not whole laws, repeat, and what repeats are the generators known from physics (the Lorentz factor, the Boltzmann factor, projections, the inverse square).
- It is not "a shared seed": the repeated pieces are exactly what a physicist would list as principles. It does say that **description length of the corpus can be reduced by a small dictionary of such pieces**, which is the "ZIP" proposition of iteration 1 stated properly and with a null. The earlier stop rule (stop ZIP at formula level) was triggered on a corpus where sharing was not compared with a relabelling null; this null changes the picture for sub-expressions.
- Sharing of this kind follows from derivation: laws that belong to one family (relativistic variants, thermal factors) reuse their parent's pieces, so the 100 formulas are not independent observations. How many independent laws there are is the next question (iteration 49).
- Caveats: `sympy` canonicalises expressions (e.g. `1/2*m*...`), so counts depend on its normal form; dimensions play no role in this measure (iteration 48 combines both); one corpus.

## Next

```mermaid
graph TD
  I47([iter 47: sub-structure is shared beyond null]) --> I48[48 dictionary: greedy compression, bits saved by the top k shared pieces, with the relabelling null]
  I48 --> I49[49 derivation graph: group the 100 formulas by shared parent, count independent laws]
```
