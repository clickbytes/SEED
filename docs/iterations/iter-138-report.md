# Iteration 138 report (2026-12-07): are textbook dynamical systems more symmetric than shape-matched random ones?

- **Plan:** [`iter-138.md`](iter-138.md), committed before any run (commit 109607a) together with the data (`data/odebench/`).
- **Script and output:** `experiments/2026-12-07-iter138/sym138.py`, `output-sym138.txt`.
- **Records:** probe 178 and summary item 56. The plan named 177 and 55; these went to the parallel session's iteration 136 by agreement.
- **Scope:** review-128 item 7, route 2.

## Runs before the recorded one (disclosed)

Two runs stopped before any symmetry of a data system was computed. Both fixes are in the instrument; none changed a gate or the statistic.

1. **The loader failed on the data file.** One parameter is written as `8./3.`, which `ast.literal_eval` does not accept. The loader now evaluates arithmetic on numbers exactly, as fractions, and still executes nothing.
2. **The planted gate stopped at its second system,** x' = -x abs(x). sympy differentiates abs of a complex symbol into a form its code printer cannot handle. The state variables are now declared real, so the derivative of abs is the sign.
   - Only the first planted system had been computed: (1, 0, 1, 0), as expected.

## Instrument (gates met)

- **O-G1:** all seven planted systems give the hand-derived values of S, T, Z and R. Among them are the harmonic oscillator (1, 0, 1, 2), the pendulum (0, 0, 1, 2) and Lorenz (0, 0, 1, 0).
- **O-G0:** 63 of 63 entries parse. Five duplicate strings count once (one laser form, two Lorenz, two Rössler), which leaves 22 one-dimensional and 36 higher-dimensional unique systems.

## Results (36 unique systems of dimension 2 to 4; 1,000 joint relabellings)

| class | observed (systems with at least one) | null mean | null 97.5th percentile | upper p | lower-tail p (descriptive) |
|---|---|---|---|---|---|
| S scaling | 3 (24 harmonic oscillator, 25 damped oscillator, 29 dipole) | 5.18 | 8 | 1.00 | 0.097 |
| T translation | 1 (63 SEIR: the recovered fraction does not feed back) | 5.19 | 9 | 0.999 | 0.020 |
| Z sign flips | 15 (oscillators, Van der Pol, Duffing, Lorenz, Maxwell-Bloch, Chen-Lee with 3) | 13.77 | 17 | 0.28 | 0.89 |
| R time reversal with sign flips | 6 (24, 28 pendulum, 29, 33 glider, 34 frictionless bead, 35 shear-flow rotation) | 4.07 | 8 | 0.18 | 0.93 |

One-dimensional systems (descriptive only): of 22, S 2, T 0, Z 4, R 1.

## Predictions stated before the run

| prediction | outcome |
|---|---|
| N_R above the null | **did not hold** (6 against a mean of 4.1, p = 0.18) |
| N_Z above the null | **did not hold** (15 against 13.8) |
| N_S rare in both | held (3 against 5.2) |
| N_T below the null | held descriptively (1 against 5.2, lower-tail p = 0.020; not a registered test) |

## Reading (fixed in the plan)

1. **No class reaches p <= 0.0125. There is no evidence in this corpus** that textbook dynamical systems have more scalings, translations, sign-flip symmetries or time-reversal symmetries than random systems built from the same operators and constants.
2. **The reversible systems are the frictionless ones,** as expected physically: oscillator, pendulum, bead, dipole, glider, rotation in shear flow. But the operators themselves already carry much of this: sin is odd, cos and even powers are even. Moving the variables around the same expression gives reversibility in 4 of 36 systems on average.
3. **The null is conditional on the operators and constants of each system** (plan item 3). So this result says nothing about symmetry built into the choice of operators. It says only that, given the operators, the variables are not placed so as to add symmetry.
4. **Nothing becomes a lead or a finding.**

## Limits

- One corpus of 36 multidimensional systems, chosen by its authors partly as "iconic" textbook examples.
- Only four finite symmetry classes. Neither general Lie point symmetries nor discrete symmetries beyond sign flips are covered.
- The relabelling null can drop a variable from a system, which inflates T in the null.
- dysts was not used.
