# Iteration 304 · common heavy masses at distinct cutoff values

Status: complete

Five of the ten tested cutoff pairs have overlapping sampled two-point mass intervals, and each overlap yielded an explicitly verified common-mass pair. The fixed-threshold inverse calculation inferred a light mass for each root, then removed the heavy-threshold override and recovered both endpoint equations and the intended heavy mass. The largest restored absolute equation residual was (7.11×10^{-17}).

| Log fractions of the reduced-to-full cutoff span | Common heavy mass (GeV) | Light masses (eV) |
|---|---:|---:|
| 0 and 0.20 | (2.243205×10^{13}) | 0.0412825 and 0.0580639 |
| 0.20 and 0.50 | (3.083287×10^{13}) | 0.0424692 and 0.0562785 |
| 0.50 and 0.80 | (3.909029×10^{13}) | 0.0445259 and 0.0531886 |
| 0.50 and 1 | (4.073467×10^{13}) | 0.0427510 and 0.0558583 |
| 0.80 and 1 | (4.501820×10^{13}) | 0.0462554 and 0.0505936 |

The other five pairs have no overlap between their 0.04 and 0.06 eV sampled endpoints. In particular, the reduced and full Planck sampled intervals are separated by (1.472750×10^{13}) GeV. These gaps are not exclusions for other solution branches or unsampled input values. The verified pairings illustrate why heavy mass alone need not select the cutoff when the light mass is allowed to vary. All other inputs are fixed as in 301.

Reproduce with `python experiments/2026-12-11-iter304/common_mass.py`. [Full output](../../experiments/2026-12-11-iter304/output-overlap.txt).
