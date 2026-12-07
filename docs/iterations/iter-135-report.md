# Iteration 135 report (2026-12-07): which equations of motion do rotations, Lorentz boosts and Galilean boosts allow?

Plan: [`iter-135.md`](iter-135.md), committed before the run (commit 53b577d); the script was run once, after the plan. Script and output: `experiments/2026-12-07-iter135/eom135.py`, `output-eom135.txt`. Probe 176. Review-128 item 7, route 1.

## Instrument (all gates met)

- **E-G0.**
  - Rotations leave 4 + 14 = 18 invariants, as counted by hand.
  - Rotations and Lorentz boosts leave 2 + 5 = 7.
- **E-G1.** The two methods give the same degree-1 counts: 4, 2 and 2.
  - Method 1 works on jets.
  - Method 2 works on operator symbols. It is a separate implementation, and the only one that handles the complex field.
- **E-G2.** All seven planted expressions come out as expected.
  - The wave operator is Lorentz invariant.
  - The Laplacian is Galilean invariant; the heat operator is not.
  - i d_t + Lap/(2m) is invariant under Galilean boosts with the phase rule, for m = 1 and m = 2. The wrong ratio, i d_t + Lap at m = 1, is not.
  - In 1+1 dimensions, u_t u_xx - u_x u_tx is Galilean invariant.

## Results (3+1 dimensions, real scalar, jets to order 2, degree 1 and 2: 135 monomials)

| symmetry | degree 1 (linear equations) | degree 2 | total of 135 | linear equations of order <= 2 that remain |
|---|---|---|---|---|
| rotations (and translations) | 4: u, u_t, u_tt, Lap u | 14 | 18 | any combination of these four |
| + Lorentz boosts | 2: u, box u | 5 | **7** | box u + m^2 u = 0 (Klein-Gordon): one free ratio |
| + Galilean boosts, real scalar | 2: u, Lap u | 5 | **7** | Lap u = k u only: **no time derivative survives** |
| + Galilean boosts with the phase rule of mass m (method 2, complex field) | 2: 1, i d_t + Lap/(2m) | not computed | | **i psi_t + Lap psi/(2m) + V psi = 0 (Schrödinger)**: the ratio of d_t to Lap is fixed by m |

Without time derivatives, none of the 5 degree-2 Galilean invariants of the real scalar has one either (checked by forcing their coefficients to zero: the dimension stays 5).

Control in 1+1 dimensions (27 monomials, no rotations):
- Lorentz boosts leave 2 + 5.
- Galilean boosts leave 3 + 8. Two of the degree-2 Galilean invariants carry time derivatives: u_t u_xx - u_x u_tx, and the Hessian determinant u_tt u_xx - u_tx^2, which any map of determinant 1 preserves (checked directly after the run with the script's `is_invariant`; post hoc).
- So "no time derivative" is a property of 3 dimensions with rotations at degree <= 2, not of Galilean boosts alone.

## Predictions stated before the run

- **The parallel session's, given to the owner:** a real scalar under Galilean boosts keeps only terms without time derivatives, 2 + 5 = 7. **Held.**
- **This session's:** the phase rule gives the span of 1 and i d_t + Lap/(2m). **Held**: the basis vectors are 2i p_t + p^2 for m = 1 and 4i p_t + p^2 for m = 2.

## Reading (fixed in the plan)

1. **The analogue of "3 of 45".**
   - Of the 135-dimensional space of candidate expressions, rotations leave 18 dimensions; adding either kind of boost leaves 7.
   - Of the 15 linear operators of order <= 2, rotations leave 4, and each boost group leaves 2.
   - So symmetry removes 13 of 15 directions in the space of linear equations.
2. **Symmetry plus the choice of how the field transforms fixes the form of the equation; one number per equation stays free.**
   - Lorentz: Klein-Gordon, where the free number is the mass.
   - Galilean with a real scalar: no evolution equation at all.
   - Galilean with a phase: Schrödinger, where the free number is the mass. It appears twice, in the phase rule and as the ratio of the coefficients, and invariance requires the two to be equal. This is Bargmann's superselection of mass, recovered here as a linear condition.
   - This is the split between rung T1 (form fixed by symmetry) and the free inputs (one ratio per equation), seen in equations of motion rather than in mass terms.
3. **Nothing goes to `findings/`.** The content is textbook, recomputed in a defined space (see the prior art in the plan); no step brings outside information (rule 16).

## Limits

- One real scalar or one complex field, to order 2 and degree 2.
- The Bargmann case counts linear operators only.
- Degree-2 counts are invariant densities, not Lagrangian counts: the quotient by total derivatives was not taken.
- No fields with spin. No velocity-shift representation (Burgers and Euler).
- Route 2 of item 7 was not run; the published tool for it is ODESym (Kahlmeyer, Merk and Giesen, arXiv 2506.19550).
