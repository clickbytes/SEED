# Iteration 84 report (2026-12-06)

Plan: [`iter-84.md`](iter-84.md). Output: `experiments/2026-12-06-iter84/output-iter84.txt`. Probe 124. Accounting over the 20 formulas of both corpora that contain `h`.

| outcome of h -> 2 pi hbar | formulas |
|---|---:|
| pi before 14, after 9 | |
| lose every pi (cycle pi) | 11: `h omega/2pi`, Bose and Planck factors, spin precession, Bohr magneton, `sin(2 pi E t / h)`, `4 pi B mu / h`, `h^2/(8 pi^2 E d^2)`, ... |
| keep a pi | 3: Bohr radius (`4 pi epsilon hbar^2/(m q^2)`: the sphere), Planck law (`pi^2`: the density of modes), thermal wavelength (`sqrt(pi)`: Gaussian normalisation) |
| gain a pi | 6: all written with frequency `nu`, wavelength or energy `h nu` (de Broglie, Compton, photon energy, photoelectric effect, Compton shift) and the hydrogen levels in the `h` form |

Prediction (kept pi are geometric or normalisation, none is a bare `2 pi` times hbar): **held** on these 3 (sphere, mode density, Gaussian).

## Reading

- 11 of 14 pi-containing formulas lose every pi when Planck's constant is written as `2 pi hbar`: those pi are cycles, as lead 7 expected. The 6 formulas that gain a pi are written in terms of ordinary frequency or wavelength, where the cycle is `2 pi` of angular frequency: the same cycle in the opposite convention. So the cycle pi is attached to the **convention** (h with nu, hbar with omega); the three that stay are geometric.
- This is the one-hand count of lead 7, in a corpus where the other half of the pi-nodes (the geometric ones) was already found in iteration 81. Together: the pi of a formula is geometry (kept), a cycle (removed by hbar/omega) or Gaussian normalisation. No pi remains unexplained among the formulas with `h`.

## Next

```mermaid
graph TD
  I84([iter 84: 11 of 14 lose pi with hbar; 3 geometric kept]) --> I85[85 lead 2: minimal number of base dimensions, SI against Gaussian]
  I85 --> I86[86 synthesis: units, cycles, geometry, normalisation together; remaining numbers]
```
