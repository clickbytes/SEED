# Iteration 132 report (2026-12-07): the exact number of operators that symmetry allows

Plan: [`iter-132.md`](iter-132.md), committed before the recorded run (commit f24998e); the script had been run once, exploratorily, before the plan, so the gates are checks of the instrument, not blind. Script and output: `experiments/2026-12-07-iter132/hilbert132.py`, `output-hilbert132.txt`. Probe 172. Item 3 of [`../review-128.md`](../review-128.md). Bookkeeping, not a finding.

## Gates

| gate | result |
|---|---|
| HS-G0, published counts: dimension 5 to 8, one generation, 2, 84, 30, 993 (Henning, Lu, Melia and Murayama, abstract level); three generations, 12 and 3,045 at dimensions 5 and 6 | **met**, all exactly (imaginary parts below 2e-12). The plan also listed 1 at dimension 2 and 10 at dimension 4; those two are my own outputs, not published numbers (the first is H dagger H) |
| HS-G1, derivative-free count at dimension 4, one generation, is 13, and the count with total derivatives removed is 10, difference 3 | **numerically met for one generation, and the reading built on it is withdrawn** (below) |

## Counts (no right-handed neutrino)

| dimension | one generation | three generations |
|---|---|---|
| 2 | 1 | 1 |
| 4, derivatives and equations of motion on | 10 | 18 |
| 4, derivative-free (field strengths and fermion bilinears all counted) | **13** | **61** |
| 5 | 2 | 12 |
| 6 | 84 | 3,045 |
| 7 | 30 | not run |
| 8 | 993 | not run |

The derivative-free count at dimension 4 is exactly: Yukawa operators 6 (one generation: three complex couplings with their conjugates) or 54 (three generations: 3 matrices of 9 complex entries, with conjugates), 1 quartic, 6 field-strength operators (F_L squared and F_R squared for each of the three groups).

## What the plan got wrong

The plan read the difference 13 - 10 = 3 as "the three theta terms, removed as total derivatives". The three-generation counts refute that reading: 61 against 18 is a difference of 43. The difference is, in both cases, the number of gauge-invariant flavour currents minus 3 (6 - 3 for one generation: five fermion species and the Higgs; 46 - 3 for three: 9 per species and one for the Higgs). That pattern is observed, not derived. I believe (from memory of the method, not checked in the paper) that at dimension 4 and below the series does not count Lagrangian terms: the divergences of the currents are total derivatives that equations of motion turn into Yukawa-type operators, and the paper corrects the series at those dimensions. Whatever the explanation, **the "with derivatives" counts at dimension 4 (10 and 18) are not a count of allowed terms and are not used**. The published use of the series is at dimension 5 and above, and so is the check of the instrument.

## What stands

1. **Exact count of what symmetry allows at renormalisable level.** 13 operators with one generation (6 Yukawa, 1 quartic, 6 field strength), plus the mass term of the Higgs (dimension 2): 14 real couplings for one generation without a right-handed neutrino (3 complex Yukawa couplings = 6 real, 1 quartic, 3 gauge couplings and 3 theta angles from the six field-strength operators, 1 mass). Three generations: 61 operators. The earlier count of analysis 120 (3 allowed of 45 fermion mass terms) is the Yukawa part of this and agrees with it.
2. **Lead 33.** With this count the review's point is exact: of the 13 symmetry-allowed operators at dimension 4 the coefficient of one (the theta term of QCD) is measured to be zero to about 1e-10, so "an allowed term of lowest dimension is absent" is met by it in the literal sense. From memory, not derived here: the other two theta angles are unobservable (they can be rotated away using the anomalous baryon and lepton numbers). The scope given to lead 33 in the review of iteration 128 stands; the count only makes it exact.
3. **Above dimension 4 symmetry allows many more couplings than the 28 inputs of the ledger**: 2 and 84 complex coefficients at dimensions 5 and 6 for one generation, 12 and 3,045 for three. These are the operators of the effective theory below the cutoff, not inputs of the Standard Model. The count says how much freedom symmetry leaves to anything beyond the renormalisable Lagrangian; it says nothing about their values.

## What this does not do

It does not give bits. Whether the exact count changes the bit accounting of analysis 120, section 3.2, is a separate question. It does not compute the 19 physical parameters of the three-generation Standard Model from the 61 + 1 operators (that needs the flavour rotations of the fields, which the series does not use). The count has no right-handed neutrino; with one the number of operators changes and so does the argument of lead 33 (Dirac or Majorana mass, see the review). One analyst, one script; a second implementation (for example the published Mathematica or Python code) was not run.
