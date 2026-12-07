# Iteration 132 plan (2026-12-07): the exact number of operators that symmetry allows

Item 3 of [`../review-128.md`](../review-128.md), section 7 (the numbering skips 131: its plan, the owner's spectral test, is held and not part of this iteration). Written and committed before the recorded run. **Honest status of the controls:** the script was run once, exploratorily, before this plan to see whether it works, and the published numbers came out (below). The gates are therefore not blind; they are the check that the instrument is the published one.

## Question

Layer 3 of the critical review of iteration 44 (what symmetry allows) was never measured: analysis 120, section 3.1, counted only fermion bilinears (3 of 45 mass terms allowed). The exact count of independent invariant operators, with field strengths and derivatives, equations of motion and total derivatives accounted for, is the Hilbert series of the Standard Model fields. It is published (Henning, Lu, Melia and Murayama, arXiv 1512.03433, abstract level here) and this iteration reproduces it with a script of my own and uses it for the two statements of the report that depend on it.

## Instrument and gates

`experiments/2026-12-07-iter132/hilbert132.py`: the Hilbert series by exact averaging over roots of unity, one and three generations, no right-handed neutrino (the published count).

- **HS-G0 (instrument)**: operators by dimension for one generation: 1 at dimension 2, 10 at dimension 4 (derivatives on), 2 at dimension 5, 84 at dimension 6, 30 at dimension 7, 993 at dimension 8; for three generations 12 at dimension 5 and 3,045 at dimension 6. All must come out exactly (integers; the imaginary parts must vanish to 1e-9).
- **HS-G1**: the derivative-free count at dimension 4, with field strengths, for one generation is 13, and the difference to the count with total derivatives removed (10) is 3.

## Reading fixed in advance

1. If HS-G0 is met, the count of allowed terms of dimension 4 or less is read as: 6 Yukawa couplings (three complex ones), 1 quartic, 3 gauge kinetic terms, **3 further Lorentz and gauge invariant field-strength terms that are total derivatives in perturbation theory** (the theta terms of SU(3), SU(2), U(1)). This bears on lead 33 ([`../leads.md`](../leads.md)), whose failure criterion is "an allowed term of lowest dimension that is absent": the review of iteration 128 said the theta term of QCD meets it. The exact count shows in which sense it is "allowed" (gauge and Lorentz invariant, not removed by equations of motion) and in which it is not counted (removed as a total derivative by the series). Physical relevance of each theta term is not derived here (from memory: only the QCD one is observable; the others can be rotated away with the anomalous baryon and lepton number).
2. The number of independent real parameters of the renormalisable Lagrangian with three generations before and after field redefinitions (62 and 19 in the usual count, from memory) is *not* computed here; it is stated as the point where the Hilbert series stops being the right tool.
3. No claim about bits. Whether the exact counts change the bit accounting of iteration 120 (analysis section 3.2) is a separate question.
