# Iteration 72 report (2026-12-06)

Plan: [`iter-72.md`](iter-72.md). Output: `experiments/2026-12-06-iter72/output-iter72.txt`. Probe 114.

The extension (invariance up to a total derivative: dL linear in the velocities with zero curl, no velocity-independent part) classifies all 8 Lagrangians as registered, including the Landau-gauge magnetic field, now correctly found rotation-symmetric (it was missed by the strict test of iteration 71). The 7 other classifications did not change. Controls: 0 of 5 symmetric Lagrangians with `c1 x^2` added still reported. Targets met.

Limits: the total-derivative test covers F depending on positions only (not on time or on velocities), and rotations only in the plane; corpus written with the answer in view.

## Next

```mermaid
graph TD
  I72([iter 72: gauge-equivalent symmetry found]) --> I73[73 bits: how many bits of the 8 Lagrangians' equations of motion the symmetries save, vs a relabelled null]
  I73 --> I74[74 final summary, F008 if the measure has a control]
```
