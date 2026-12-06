# Iteration 81 report (2026-12-06)

Plan: [`iter-81.md`](iter-81.md). Output: `experiments/2026-12-06-iter81/output-iter81.txt`. Probe 121. All 286 formulas; 69 product nodes containing pi, in 66 formulas.

| class (rules written first) | Feynman and bonus | own corpus | all |
|---|---:|---:|---:|
| G, geometric table with a length | 12 | 8 | 20 |
| C, cycle (2 pi with time, frequency or h) | 8 | 0 | 8 |
| N, normalisation (half-integer power) | 3 | 4 | 7 |
| P2, pi squared or higher | 3 | 3 | 6 |
| O, other | 14 | 14 | 28 |

The registered rules explain 35 of 69 nodes (51%). **Association test** (coefficient 2, 4 or other against companion: squared length, first-power length, time-like, none): chi-square 29.6, permutation p < 0.0001 (0 of 10,000). Gate: **met**. The table: coefficient 4 goes with a squared length 11 times and coefficient 2 never; coefficient 2 goes with time-like companions 8 times and with first-power lengths 4 times.

## The 28 unexplained nodes, read after the run (post hoc, my judgement, no test)

- **19 contain epsilon or G** with a multiple of 4 pi: `4 pi epsilon` (fine-structure constant, Bohr radius, Larmor power `6 pi epsilon = (3/2) 4 pi epsilon`, dipole field), `8 pi G` and `4 pi G` (Friedmann, critical density, Hawking temperature, Eddington luminosity). This is the sphere's 4 pi again, carried by the coupling constant instead of by an explicit r^2: in SI the Coulomb constant is written 1/(4 pi epsilon), and Einstein's and Poisson's equations carry 8 pi G and 4 pi G for the same reason (flux through a sphere). The rule "G needs a length in the node" misses them by construction.
- 3 are `h` with 4 pi or 8 pi (`hbar/2`: a cycle with a factor 2); 2 are full cycles without an explicit time in the node (pendulum, diffraction angle); 3 are integrated geometry (Poiseuille `pi R^4/8`, Stokes `6 pi R`, Klein-Nishina `pi r_e^2` with the radius hidden in constants); 1 is the Fermi sphere (`pi^(4/3)`).
- P2: `4 pi^2` in Kepler's law is `(2 pi)^2` (a cycle squared); `pi^2/d^2` and `pi^2 hbar^2/L^2` are standing waves (half-cycles squared); the hydrogen energy carries `(4 pi epsilon)^2`.

If this reading is right, almost every pi in the two corpora is one of three things: **a sphere or circle (4 pi, 2 pi r, pi r^2), a cycle (2 pi), or a Gaussian normalisation**, and the "other" class is the sphere hidden in epsilon and G. That is the registered 51% plus a post hoc 40% that needs its own registered test before being counted.

## Caveats

- Known physics: this is Gauss's law and the definition of angular frequency. The measurement is that written-first rules capture half the nodes and that the coefficient is tied to the companion (p < 0.0001).
- The epsilon/G reading is post hoc and must be tested with a rule fixed before looking, on formulas not used here (the own corpus and the Feynman set were both read to form it). The Gaussian-unit formulas in the bonus set are a natural test: there the 4 pi moves from the constant into the field equations.

## Next

```mermaid
graph TD
  I81([iter 81: sphere, cycle, normalisation: 51% by rule, p < 0.0001; rest is 4 pi inside epsilon and G, post hoc]) --> I82[82 registered test of the hidden sphere: rule for epsilon and G nodes, tested on a held-out split and on the Gaussian-unit formulas]
  I82 --> I83[83 dimension of space: the n-sphere formula predicts the coefficient for 2D and 1D systems; check line and plane sources]
  I83 --> I84[84 finding F008 if 82 and 83 hold]
```
