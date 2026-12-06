# Iteration 71 report (2026-12-06)

Plan: [`iter-71.md`](iter-71.md). Output: `experiments/2026-12-06-iter71/output-iter71.txt`. Probe 113.

Result: 8 of 8 Lagrangians classified as written in advance (rotation-invariant: free particle, isotropic oscillator, Cartesian Kepler, symmetric-gauge magnetic field; not invariant: anisotropic oscillator, uniform gravity, Landau gauge, central potential plus uniform field). Controls: 0 of 4 invariant Lagrangians with an added `c1 x^2` still reported invariant. Targets met.

## Caveat that matters

The Landau-gauge case is marked "not invariant" and the finder agrees, because the test is **strict** invariance of L. Physically that system is rotation-symmetric: the rotation changes L only by a total time derivative (a gauge transformation), which a strict test cannot see. The finder therefore misses symmetries that hold up to a total derivative; a real Noether finder needs that extension (testing dL = dF/dt for some F). This is a limit of the instrument, written down here rather than hidden in the expected column.

## Reading

Together with iteration 70, the instrument covers coordinate translations, time translation and Cartesian rotations, strictly. Both corpora are small and written with the answer in view.

## Next

```mermaid
graph TD
  I71([iter 71: rotation test 8/8; strict invariance only]) --> I72[72 up-to-total-derivative symmetries: solve dL = dF/dt for F]
  I72 --> I73[73 symmetry-compression measure on the written equations of motion]
```
