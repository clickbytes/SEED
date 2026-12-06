# Iteration 98 report (2026-12-06)

Plan: [`iter-98.md`](iter-98.md). Output: `experiments/2026-12-06-iter98/output-iter98.txt`. Probe 134. Data: `data/feynman-units/` (`units.csv`, `FeynmanEquations.csv`, `BonusEquations.csv`) from the public repository `jpbruneton/QDSR`, path `Targets/Feynman_with_units/`, a copy of the Udrescu-Tegmark release; its 100-equation table equals the table used by the project (100 of 100 formulas identical). The original MIT page and the AI Feynman repository did not serve the file. Provenance caveat: the file comes from a third-party copy, not from the authors' site.

## Result

- `units.csv`: 120 variable names with exponents of (m, s, kg, K, V); converted to the project's base with volt = kg m^2 s^-3 A^-1.
- Against my assignments (`feynman.ASSIGN`), by variable and equation: **446 of 465 entries agree (96%)**, 19 disagree, 0 names missing.
- **All 100 equations are homogeneous under the authors' units** (gate at least 95%: met, 100%).

## The 19 disagreements, read one by one (my judgement)

| equations | authors | mine | reading |
|---|---|---|---|
| I.11.19 (7 entries: x1..y3, A) | lengths, area | dimensionless | the authors are finer; my assignment was dimensionless, an under-specification of mine (the formula is homogeneous both ways) |
| I.30.3, I.37.4 (5 entries: intensities) | light intensity | dimensionless | authors finer; mine treated intensity as dimensionless because only ratios or sums of equal terms occur |
| I.40.1 (n, n0), II.11.27, II.11.28 (n, alpha) (6 entries) | dimensionless | number density, volume polarizability | mine finer; the authors take `n` and `alpha` as dimensionless, which keeps the equations homogeneous (only products `alpha n` and ratios `n/n0` occur) |
| I.43.16 (mu_drift) | "drift velocity constant" | mobility | different name for the quantity; both make the equation homogeneous at the output chosen |

None of the 19 breaks homogeneity in either direction: they are cases where only a combination of the variables is fixed by the equation, so two assignments are both consistent. They do not change the numbers of the earlier iterations by more than the amount iteration 99 measures.

## Next

Iteration 99 re-runs the dimension-dependent tests with the authors' units.
