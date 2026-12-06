# Iteration 36 report (2026-12-06)

Plan: [`iter-36.md`](iter-36.md). Output: `experiments/2026-12-06-iter36/output-iter36.txt`. Probe 083. Data: xraydb L-beta1 (L2), Z = 40..80.

L-beta1: rms 0.039%, s = 5.40, b = 4.71e-05. Free power law: rms 0.437% (p = 2.47, s = 0).

Gate (b closer to the L-alpha1 value 6.75e-06 than to the K value 2.2e-05, and within a factor 2): **fail**. b is 7 times the L-alpha1 value and 2.1 times the K value.

## Reading

- The coefficient is not a property of the shell: the two L lines give 6.75e-06 and 4.71e-05, a factor of 7 apart, while the two K lines agreed within the 5% grid step. Together with iteration 35, "one relativistic coefficient" is limited to the two K lines.
- L-beta1 is not a clean 2 -> 3 transition line in the simple screened-hydrogen picture (it mixes in the 3d/3s/4d structure differently from L-alpha1), and for this line the free power law fits far worse (0.437%) than the two-parameter-shape model (0.039%); so the extra term is absorbing structure, not necessarily relativity. The coefficient b is an effective fit parameter and the alpha^2 comparison stays dropped: with b varying by a factor of 7 across lines, a match of any one of them to a constant would be meaningless.
- Net verdict for the Moseley thread: the free-shift power law is a good local description (Z windows), a fixed exponent 2 plus an extra term describes each line better over a wide range, and the extra coefficient is line-specific. No transferable constant was found.

## Next

```mermaid
graph TD
  I36([iter 36]) --> K1[37 theory-side: compute the screened-hydrogen plus first-order relativistic prediction for b per line and compare, a falsifiable version]
  I36 --> K2[37 primary-source line table]
  I36 --> K3[owner decisions 1-3]
```
