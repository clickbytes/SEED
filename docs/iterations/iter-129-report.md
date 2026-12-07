# Iteration 129 report (2026-12-07): the published Higgs-vev windows next to iteration 127

Plan: [`iter-129.md`](iter-129.md), committed before the script was run (commit 8c7da11); the expected values were worked out by hand while reading, so nothing here was blind. Script and output: `experiments/2026-12-07-iter129/window129.py`, `output-window129.txt`. Probe 169. **Post hoc reconciliation; nothing enters `findings/`.** What was read and how much of each paper is in the plan.

## Gate

| gate | result |
|---|---|
| C1 and C2: published numbers come out of the published inputs within 0.02 | **not met as written**: 0.390 (printed 0.39), 1.18 and 1.37 (printed 1.2 and 1.4), 1.40 and 2.69 (printed 1.4 and 2.7); the largest difference is 0.032. Every value equals the printed one at the printed number of digits. The tolerance was tighter than the precision of the printed numbers, which is an error of the plan |
| C3 (Adams, equation 21), no gate | lower value 0.41 (printed 0.40); upper value 2.79 (printed 2.7) with my assumed m_d0 = 4.7 MeV; the ratio 6.88 (printed 6.9) does not depend on that assumption |

## Results

**1. The lower edge is the same condition with a different input.** Every source uses "the hydrogen atom does not capture its electron". Damour and Donoghue take the electromagnetic part of the neutron-proton splitting as 0.5 MeV (potential and bag models) and get 0.39. With the splitting anchored to its measured value and the electromagnetic part at 0.868 MeV (model M2 of iteration 127) the same formula gives 0.526, which is the M2 edge of iteration 127. Model M1 (0.50) uses the central lattice values of Borsanyi et al., whose total splitting is 1.52 MeV, not the measured 1.2933. So the published 0.39 and our 0.50 to 0.53 do not disagree about the condition; they differ in one number, and the newer input gives the higher edge.

**2. Iterations 125 and 127 did not ask whether the deuteron decays weakly.** The deuteron is stable against d -> p p e nu only while its binding energy exceeds m_n - m_p - m_e (Agrawal et al., section 3; Jaffe et al.; Adams, equation 16). In our universe 2.22 MeV stands against 0.78 MeV. Along line D1 of iteration 127 the decay opens at:

| model | binding energy fixed | binding energy falling linearly to zero at z* = 2.38 / 2.73 |
|---|---|---|
| M1 | vev x 1.61 | x 1.34 / 1.37 |
| M2 | vev x 1.87 | x 1.44 / 1.49 |

Agrawal et al. give 1.2 and 1.4 for their two nuclear models. The linear fall of the binding energy is their assumption, not a result; with it, the slope implied by the KSW threshold of iteration 127 (1.29 MeV) equals the slope of their one-boson-exchange model (1.3 MeV). **The upper edge of iteration 127 (2.4 to 2.7, "the deuteron is bound") is therefore not the first condition that fails for the deuteron: a stable deuteron is lost between 1.3 and 1.9 times the vev in the models of iteration 127.** By the reading fixed in the plan, the report of iteration 127 and summary item 46 are corrected.

**3. All edges in one table** (multiplier of the vev; alpha and the QCD scale fixed):

| condition | edge | source | input behind it |
|---|---|---|---|
| hydrogen atom stable | above 0.39 | Damour and Donoghue 2008 | electromagnetic part 0.5 MeV |
| hydrogen atom stable | above 0.50 to 0.53 | iteration 127 | 1.00 MeV (lattice) and 0.87 MeV (anchored) |
| carbon made in stars | above 0.90 | Jeltema and Sher 1999 | a 4% fall of an averaged nucleon potential; the authors call the method imprecise |
| deuteron stable against weak decay | below 1.2 to 1.4 | Agrawal et al. 1997 | square well; one-boson exchange |
| deuteron stable against weak decay | below 1.3 to 1.9 | this iteration, post hoc | models of iteration 127 |
| deuteron bound | below 1.33 | Golowich, quoted in a footnote by Damour and Donoghue | scalar coupling 5.2% lower |
| deuteron bound | below 1.4 to 2.7 | Agrawal et al. 1997 | the same two models |
| deuteron bound | below 2.4 to 2.7 | iteration 127 | lattice-based thresholds in the pion mass |
| heavy nuclei bound | below 1.36 +- 0.14 (1.64 at 95%) | Damour and Donoghue 2008 | the scalar central potential weakens as the pion mass rises |
| neutrons stable inside nuclei | below 5 | Agrawal et al. 1997 | neutron-proton splitting above about 8 MeV |

**4. A disagreement between sources that this iteration cannot settle.** Damour and Donoghue find that all heavy nuclei unbind at 1.36 +- 0.14 and quote 1.33 for the deuteron. The lattice-based thresholds used in iteration 127 keep the deuteron bound up to 2.4 to 2.7. Damour and Donoghue themselves call the deuteron bound "less robust" and cite "extra subtleties in estimating the quark-mass sensitivity of the two-nucleon systems". The upper edge is uncertain by a factor of two between published methods; iteration 127 quoted one side of it.

**5. Whether these edges matter is disputed in the literature.** Adams (section 2.2) removes the conditions "the deuteron is stable" and "the diproton is unbound" on the ground that stars still work without them, and keeps hydrogen and the stability of nucleons inside nuclei; his window for the down-quark mass is a factor of about 7. Agrawal et al. write that universes with a smaller vev, where hydrogen is unstable, would still have complex nuclei and "sufficient building blocks for some form of life". This project states conditions for named objects (hydrogen, the deuteron) and makes no statement about habitability; that restriction stays.

**6. Two checks that came out in agreement.** Adams reads the lattice result of Borsanyi et al. as: alpha can rise by a factor of 2 and the quark-mass difference can fall by a factor of 2 before hydrogen is lost. Iteration 125 has 2.01 (1.90 anchored) and 0.60 (0.64). On the QCD scale along the vev line: Damour and Donoghue hold it fixed, as iteration 127 did; Agrawal et al. note that it moves as the vev to the power 0.25 to 0.3 through the quark thresholds and neglect this in their deuteron model; Jeltema and Sher include it with the power 0.25. Neither Damour and Donoghue nor this repository carries it through the hydrogen edge, so "the vev line" of iteration 127 is a line at fixed QCD scale, not at fixed high-energy coupling.

## Geng and Marshak, read in full

The preprint of the 1989 paper is public as a scan in the KEK library (found through INSPIRE). It confirms what was recorded from the abstract and adds three things. (a) The argument assumes that fermion masses come only from symmetry breaking and takes the minimal set; the triangle and SU(2) global anomalies fix the representations, and the mixed gravitational anomaly is needed to fix the hypercharges. (b) Their footnote 13 records a remark of Georgi: the hypercharges can instead be fixed by the fermion masses generated by the Higgs field. That is the content of the erratum to iteration 115 (charges follow from anomalies together with the Higgs couplings), known in 1988. (c) They state that the conditions place no limit on the number of generations and suggest an anomaly not yet identified might. Several displayed equations are missing from the scan's text layer; the derivation was followed through the prose, not checked line by line.

## Limits

Post hoc. One analyst. Of the six papers on the window, two were read in full, three in the sections named in the plan and one (Donoghue et al. 2010) in its abstract and one equation. The weak-decay edge rests on an assumed linear fall of the binding energy and on thresholds whose own errors (+-0.29, +-0.31) were not propagated. No uncertainty is attached to any edge in the table beyond what the sources print.
