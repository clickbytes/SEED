# Iteration 138 plan (2026-12-07): are textbook dynamical systems more symmetric than shape-matched random ones?

Item 7 of [`../review-128.md`](../review-128.md), route 2: symmetries of a collection of ordinary differential equations. The numbering skips 136 and 137, which the parallel session holds for review items 2 and 8. Written and committed before any run. The data file was read before this plan (listing of the 63 equation strings), but no symmetry was computed.

## Prior art (read before the plan)

- **Kahlmeyer, Merk and Giesen** (AAAI 2025, arXiv 2506.19550, code ODESym) find Lie point symmetries of first-order systems by symbolic regression.
  - They tested ten two-dimensional systems against Mathematica's SYM.
  - They note that every ODE has at least one symmetry, its own flow, and that any multiple of that generator is again a symmetry. They therefore remove that part before counting.
- **First-order systems have infinitely many point symmetries** [memory: Olver; Stephani]. A count of general point symmetries therefore does not separate one system from another.
- **This iteration** restricts the question to four finite classes, which can be decided exactly or to numerical precision. It does not use ODESym.

## Data

`data/odebench/strogatz_equations.py` (ODEBench of d'Ascoli et al., arXiv 2310.05573; MIT licence; sha256 in `data/odebench/SHA256SUMS.txt`).

- The file holds 63 systems, mostly from Strogatz's textbook. Parameters are numeric (the first parameter set of each entry is used).
- The file is read as data with `ast`, never executed.
- Systems with the same equation string count once (Lorenz three times, Rössler three times, and one repeated one-dimensional form).
- The test uses the unique systems of dimension 2 or more: 36 by the listing read before the plan.
- One-dimensional systems are reported descriptively, because the null cannot move them.

## Symmetry classes (per system x_i' = f_i(x), autonomous)

- **S: scalings.** x_i -> lambda^(a_i) x_i, t -> lambda^b t.
  - Every sum must have terms of equal weight. Arguments of functions other than powers and abs must have weight 0. Then weight(f_i) = a_i - b.
  - S is the dimension of the solution space of these linear conditions, in exact rational arithmetic.
- **T: translations.** x -> x + eps v with f(x + eps v) = f(x), that is, Df v = 0.
  - T is the dimension of the common kernel of the Jacobian at 6 random points (SVD, tolerance 1e-9). Time translation is excluded.
- **Z: sign flips.** f_i(s x) = s_i f_i(x) with s_i = +-1.
  - Z is the number of non-identity sign patterns that pass. Each pattern is checked numerically at 5 random points with complex evaluation, 30 digits, relative tolerance 1e-15.
- **R: reversing sign flips (time reversal).** f_i(s x) = -s_i f_i(x), checked the same way.
  - R is the number of patterns that pass.

## Instrument gates (if one fails, nothing is read)

- **O-G0 (parser).** All 63 entries parse; any exclusion is listed with its reason.
- **O-G1 (planted systems, expected values derived by hand now).**

| planted system | S | T | Z | R |
|---|---|---|---|---|
| x' = -x^3 | 1 | 0 | 1 | 0 |
| x' = -x abs(x) | 1 | 0 | 1 | 0 |
| x' = x log(x) | 0 | 0 | 0 | 0 |
| harmonic oscillator x0' = x1, x1' = -2 x0 | 1 | 0 | 1 | 2 |
| pendulum x0' = x1, x1' = -2 sin(x0) | 0 | 0 | 1 | 2 |
| Lorenz (10, 28, 8/3) | 0 | 0 | 1 | 0 |
| x0' = x1, x1' = -x1 | 1 | 1 | 1 | 0 |

## Null and statistic

- **Null.** Every occurrence of a state variable in a system's equation string is replaced by one drawn uniformly from that system's variables, independently for each occurrence. Operators, constants and tree shapes are kept. There are 1,000 joint draws over the 36 systems.
- **Statistics.** N_S, N_T, N_Z and N_R are the numbers of the 36 systems with S, T, Z or R at least 1.
  - p = (1 + number of draws >= observed) / 1001, in the upper tail; the lower tail is reported descriptively.
- **Mode.** This is an explore run on one corpus: a statistic with p <= 0.0125 (Bonferroni over four) becomes a lead, never a finding (rule 16). No power requirement is set for a first measurement.

## Predictions stated before the run (recorded, not gates)

- N_R above the null: frictionless oscillators are reversible.
- N_Z above the null.
- N_S rare in both.
- N_T below the null: textbook systems use all their variables, and the relabelling can drop one.

## Reading fixed in advance

1. Each statistic with p <= 0.0125 becomes a lead: "textbook systems carry this symmetry more often than random systems of the same shape". The text names which systems carry it.
2. A statistic that does not reach the threshold means no evidence in this corpus, for this class.
3. The null is conditional on the operators and constants of each system, so a result says nothing about symmetry forced by the choice of operators.
4. Not done:
   - dysts (about 130 chaotic systems);
   - general Lie point symmetries (infinite for first-order systems; see the prior art);
   - discrete symmetries other than sign flips (for example permutations of variables, or shifts by 2 pi).

Script: `experiments/2026-12-07-iter138/sym138.py`, output `output-sym138.txt`. Records after the run: probe 177, summary item 55, review-128 item 7, data register row (added with this plan), CHANGELOG, timeline.
