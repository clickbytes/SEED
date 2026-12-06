# Iteration 94 report (2026-12-06)

Plan: [`iter-94.md`](iter-94.md). Output: `experiments/2026-12-06-iter94/output-iter94.txt`. Probe 131. Source: the unit tables on the fetched Wikipedia pages (quantity, symbol, SI units, dimension in `[M][L][T][I]` notation), parsed mechanically (`dimmap94.py`).

## Result

- The map has **114 symbols** with a dimension; **29 symbols were dropped** for conflicting dimensions across pages (including the common single letters `E`, `B`, `I`, `V`, `L`, `M`, `N`, `P`, `Q`, `H`, `A`, `f`, `epsilon`).
- Of the 66 equations of iteration 91 (and of the widened 94), only **2 are annotated** (every symbol in the map); 1 of 2 is homogeneous (`tau_C = C R` fails: the map entry of `tau_C` does not match the quantity in that equation). The registered tests (homogeneity gate at 90%, pi census, exchange symmetry) are **not runnable**: far below the 15 equations needed.
- Cause: the unit tables list quantity names with their symbols but the symbols that appear in equations are the common single letters, which collide across pages (electric field and energy are both `E`, current and moment of inertia both `I`). A name-keyed map from these tables cannot annotate equations without a human choice per equation, and a human choice per equation would be mine.

## Erratum found while doing this iteration

The equation loader of iteration 91 used sympy's default parsing, which reads `E` as Euler's number and `I` as the imaginary unit. After fixing it (all identifiers become positive symbols) iteration 91 gives 66 equations and its gates are **not met**: limit links 5 against null maximum 5; power law 52 of 66 against 97.5th percentile 53; no pi nodes. The earlier "gates met" is retracted in `iter-91-report.md` (erratum box), `docs/summary.md` item 22, the probe log (probe 129, corrected by this probe) and `docs/negatives.md`. The original output is kept as `output-iter91-before-fix.txt`.

## Reading

On the first data not written by the project, the three formula-level findings were not confirmed: F006 and F007 did not pass their gates on 66 external equations, and F008 could not be tested (the parse leaves no pi nodes and the dimension map is too sparse). That is not a refutation, because the external set is small and its parse selects short scalar equations; it is also not support. The honest status: F005-F008 hold on corpora with project-assigned dimensions (own, Feynman) and are **untested or unconfirmed on external data**.

## Next

```mermaid
graph TD
  I94([iter 94: external dimension map annotates 2 of 66; erratum for 91]) --> I95[95 consolidation: findings README and F006/F007 text updated to say unconfirmed externally]
  I95 --> D{what would test them}
  D --> A[a per-equation dimension source: a table of equations with units, e.g. a units-annotated dataset]
  D --> B[a larger parsed set: a registered Lagrangian and formula parser on many pages]
```
