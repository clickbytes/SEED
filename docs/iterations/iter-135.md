# Iteration 135 plan (2026-12-07): which equations of motion do rotations, Lorentz boosts and Galilean boosts allow?

Item 7 of [`../review-128.md`](../review-128.md), route 1. Written and committed before any run. A draft script for method 1 was written by the parallel session and **not run**; the script of this iteration is new and was not run before this plan was committed.

## Question

Analysis 120 counted what gauge symmetry allows among fermion mass terms (3 of 45). Layer 3 of the critical review of iteration 44 asks the same of equations of motion: of all low-order, low-degree differential expressions in a field, how many does space-time symmetry allow, and does the answer differ between Lorentz and Galilean boosts?

## Prior art (read before the plan)

The invariants are known; this iteration recomputes them in a defined finite space and claims no novelty.

- Fushchych and Yehorchenko, functional bases of second-order differential invariants for the Euclid, Poincaré and Galilei algebras (arXiv math-ph/0510042).
- Fushchich, Shtelen and Serov, Poincaré-invariant nonlinear scalar equations (Springer, Mathematics and Its Applications 246, 1993).
- Cherniha, Galilean-invariant nonlinear PDEs (J. Nonlinear Math. Phys. 2, 1995).
- Galilean invariance of the Schrödinger equation through a phase rule: Bargmann (1954) and Lévy-Leblond (1967) [memory].
- Route 2 of item 7 (a Lie-symmetry finder on collections of ODEs) has a published tool: Kahlmeyer, Merk and Giesen (AAAI 2025, arXiv 2506.19550, code ODESym). Route 2 is not run here.

## Space

- **Method 1 (jets).** Real scalar u(t, x, y, z). The jet coordinates to order 2 are u, u_t, u_i, u_tt, u_ti and u_ij with i <= j: 15 coordinates.
  - Candidates: all polynomials of degree 1 and 2 with constant coefficients, 15 + 120 = 135 monomials.
  - Translations act trivially on them. The groups act linearly on the jet coordinates (u is a scalar).
  - The count is the dimension of the invariant subspace, by degree (absolute invariants).
- **Method 2 (symbols).** Linear operators L(d) of order <= 2 with constant coefficients (15 coefficients). L is invariant when its commutator with every generator vanishes, written as a polynomial identity in the symbol p:
  - rotations: p_a dL/dp_b - p_b dL/dp_a = 0;
  - Lorentz boost (c = 1): p_a dL/dp_t + p_t dL/dp_a = 0;
  - Galilean boost of a field with the phase rule of mass m: -p_a dL/dp_t + i m dL/dp_a = 0, where m = 0 is the real scalar.
  - Complex coefficients are allowed for m != 0; that count is a complex dimension. It counts equations L psi = 0 that keep their form; the expression itself changes by a phase.
- **Groups:**
  - R: rotations;
  - R+L: rotations and Lorentz boosts;
  - R+G: rotations and Galilean boosts, real scalar;
  - R+B(m): rotations and Galilean boosts with the phase rule, m = 1 and m = 2 (method 2 only).
- **Control in 1+1 dimensions** (method 1): six jet coordinates, 6 + 21 = 27 monomials, Galilean and Lorentz boosts.

Script: `experiments/2026-12-07-iter135/eom135.py`, output `output-eom135.txt`; exact rational arithmetic.

## Gates (instrument; if one fails, nothing below is read)

- **E-G0 (hand count by representation theory, written now).**
  - R gives 4 + 14 = 18. Degree 1: u, u_t, u_tt and the Laplacian of u. Degree 2: ten products of the 4 scalars, 3 dot products of the vectors grad u and grad u_t, and 1 square of the traceless part of u_ij.
  - R+L gives 2 + 5 = 7. Degree 1: u and box u. Degree 2: u^2, u box u, (box u)^2, d_mu u d^mu u, and u_munu u^munu.
- **E-G1 (two methods agree).** The degree-1 counts of method 1 equal the counts of method 2 for R, R+L and R+G (m = 0).
- **E-G2 (planted expressions).**
  - The wave operator u_tt - Lap u lies in R+L.
  - Lap u lies in R+G.
  - The heat operator u_t - Lap u does not lie in R+G.
  - i d_t + Lap/(2m) lies in R+B(m) for m = 1 and m = 2; i d_t + Lap does not lie in R+B(1).
  - In 1+1 dimensions, u_t u_xx - u_x u_tx is invariant under the Galilean boost of a real scalar (derived by hand: its variation cancels).

## Predictions stated before the run (recorded, not gates)

- By the parallel session, to the owner: R+G for a real scalar contains only terms without time derivatives, so there is no evolution equation; this gives 2 + 5 = 7. A Schrödinger equation needs a complex field with the Bargmann phase.
- By this session: R+B(m) is spanned by 1 and i d_t + Lap/(2m) (complex dimension 2), so the ratio of the two coefficients is fixed by m.

## Reading fixed in advance

1. The analogue of "3 of 45" is the dimension that each group leaves out of the 135-monomial space, reported as k of 135 by degree.
2. If the predictions hold, the record will read:
   - Lorentz symmetry leaves one linear equation of motion of order <= 2, up to one ratio (Klein-Gordon; the ratio is the mass).
   - Galilean symmetry with a real scalar leaves no evolution equation.
   - Galilean symmetry with a phase leaves exactly the Schrödinger operator, with its ratio fixed by the mass in the phase rule.
   - At this level, symmetry plus the choice of how the field transforms fixes the form of the linear equation; one number per equation stays free. This is the split between rung T1 and the free inputs, seen in equations of motion.
3. If R+G for a real scalar has an invariant with a time derivative in 3+1 dimensions, the parallel session's prediction fails. That is recorded, along with the invariant.
4. Nothing goes to `findings/`: the content is textbook, recomputed (rule 16: no step brings outside information).

## Not done

- Nonlinear equations above degree 2.
- Relative invariants other than the Bargmann phase.
- Velocity-shift representations (Burgers and Euler need a vector field).
- Fields with spin.
- The quotient by total derivatives: degree-2 counts are invariant densities, not Lagrangian counts.
- Route 2 of item 7.

Records after the run: probe 176, summary item 54, review-128 item 7, CHANGELOG, timeline.
