# Iteration 117 plan (2026-12-07): H-conic, pi in compact and non-compact formulas

Graph node E of the owner's step graph and candidate test 1 of the synthesis. Hypothesis H-conic ([`../synthesis.md`](../synthesis.md), section 3): pi appears where the relevant symmetry group is compact (rotations, cycles, definite quadratic forms) and is absent where it is non-compact (boosts, hyperbolic forms). This iteration tests the cleanest observable version on the 120 formulas of the authors' sets.

## Definitions (fixed before the classification is run)

Data: `data/feynman-units/` (100 + 20 formulas, third-party), with the authors' unit labels (`units.csv`).
- **BOOST (non-compact type):** the formula contains the variable `c` and at least one other variable whose unit label is "Velocity". This picks velocities compared with the speed of light, the structure of Lorentz transformations, relativistic mass, energy and Doppler formulas; its limits (a velocity in a non-relativistic formula with `c` for another reason) are checked by printing the list.
- **CONTROL-c:** the formula contains `c` and no other Velocity variable (c in electromagnetism and quantum formulas).
- **TRIG (periodic type):** the formula contains `sin(`, `cos(` or `tan(`; exploratory, because trigonometric functions carry the period 2 pi implicitly, so pi may be absent from the text.
- pi present = the token `pi`.

## Measures and gate

1. Share of formulas with pi in BOOST against all other formulas; one-sided Fisher exact test, **registered expectation: BOOST has a lower share** (prediction of H-conic). **Gate:** one-sided p < 0.05. With n_BOOST formulas and the base rate of about 33% (iteration 113) the test can only reject if n_BOOST is at least about 8 and none has pi; this power is stated in the report.
2. BOOST against CONTROL-c (same constant, with and without a velocity): isolates the effect of the hyperbolic structure from the effect of c.
3. TRIG: share with pi against the rest; two-sided, exploratory, no gate.
4. **Failure of the hypothesis** (for the synthesis): a BOOST share with pi equal to or above the base rate.

## Limits written now

The classification is a unit-based proxy, not a group-theoretic one; a formula with a velocity and c is not necessarily hyperbolic and one without can be. n is small. The hypothesis concerns compact against non-compact symmetry, while this test only sees the textual presence of pi in textbook laws, which iteration 113 showed travels with convention-bearing constants (h, epsilon), neither of which are in BOOST by construction.
