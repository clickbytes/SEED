# Iteration 45 plan (2026-12-06): an independent corpus

Hour of iterations started 19:47 on the single line of work of `docs/critical-review.md` section 6. Graph for the hour:

```mermaid
graph TD
  S([19:47 start]) --> I45[45 independent corpus: the 100 Feynman equations of Udrescu and Tegmark, frozen, with dimensions assigned and homogeneity-checked]
  I45 --> I46[46 layer 1 on it: unit-fixed share against the vocabulary null, null written first]
  I46 --> I47[47 definitions note: description length, bits explained per layer]
  I47 --> I48[48 layer 2: what a symmetry or an invariance adds; first operator-level step]
  I48 --> I49[49 derivation graph: count independent laws among the 100]
  I49 --> I50[50 consolidation: findings update, summary, graph of next steps]
```

Data: `data/feynman/FeynmanEquations.csv` (100 rows, retrieved 2026-12-06 from a copy in the PySR repository on Hugging Face; the MIT tarball with units was not reachable, so **units are assigned by me from the formulas**; that weakens independence of the dimensions, not of the equations or their selection).

| Node | Rule | Gate |
|---|---|---|
| 45A | assign a dimension to every variable of every equation (`data/feynman/dimensions.json`), then check that each equation is dimensionally homogeneous (arguments of exp, sin, cos, ln, tanh, arcsin dimensionless; summands equal; lhs equals rhs) | at least 95 of 100 homogeneous without special-casing; every failure listed with the reason |
