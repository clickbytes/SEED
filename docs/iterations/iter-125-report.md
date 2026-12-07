# Iteration 125 report (2026-12-07): a map of the conditions for hydrogen and deuterium

Plan: [`iter-125.md`](iter-125.md), committed before the computation (commit 8250274). Script and output: `experiments/2026-12-07-iter125/map125.py`, `output-map125.txt`. Probes 161 (sources read) and 162 (the map). Bookkeeping of two published conditions plus a derived charge statement; no finding.

## Sources read first

- **Borsányi et al. 2015, figure 3** (rendered from the arXiv HTML and read by eye; the text and caption give no multiple of alpha). Boundary of the inverse beta decay region in the quark-mass difference at alpha ratio 0, 1, 2: about 0.24, 0.67, 1.04. Table 1: splitting 1.51(16)(23) MeV = QCD +2.52 + electromagnetic -1.00.
- **Baeza-Ballesteros et al., arXiv 2611.07864 (Nov 2026), Table II**, read in the PDF: the deuteron virtual-to-bound transition at pion mass 213(13) MeV (Weinberg) and 228(13) MeV (KSW), the deuteron being **bound below it**; ensembles at 200 and 280 MeV share one lattice spacing and the paper names discretisation the principal outstanding systematic. These numbers had first appeared in an unreviewed note placed in `research/`; they are now confirmed at the source (the note itself is not part of the repository).

## Gates

| gate | result |
|---|---|
| H-G1 model boundary within 30% of the figure at alpha ratio 0, 1, 2 | **met**: differences 16%, 11%, 4% (model 0.20, 0.60, 1.00 against 0.24, 0.67, 1.04). At ratio 1 the model value lies outside the band widened by the reading error, 0.07 below the figure |
| H-G2 deuteron threshold with a stated uncertainty exists | met, with the limits below |
| H-G3 physical-point margin within 30% | **met, marginal**: model 1.009 MeV against 0.7823 MeV measured, 29% too large (recorded in the plan as known beforehand) |
| H-G4 physical point inside the region where both exist | met |

## The map

**Hydrogen** (neutron minus proton Delta = 2.52 y - 1.00 x MeV; stable iff Delta > 0.511 MeV; x = alpha ratio, y = quark-mass-difference ratio, QCD scale, mean quark mass and m_e fixed). The physical point (1, 1) has Delta - m_e = 1.0 MeV in the model. The boundary in y is 0.20 (x = 0), 0.60 (x = 1), 1.00 (x = 2) with a 16th to 84th percentile range of 0.18 to 0.23, 0.51 to 0.70, 0.84 to 1.18 (errors of Table 1 independent: an assumption). At y = 1 hydrogen is lost at **alpha x 2.01 (range 1.6 to 2.5)**; at x = 1 it is lost at **quark-mass difference x 0.60**; the proton would decay (Delta < 0) below y = 0.40 at x = 1. With the electron mass varied alone hydrogen is stable up to m_e x 2.97. The full table over x = 0 to 3 and y = -0.4 to 2 is in the output file. This is the convention "m_p fixed" of iteration 123 (convention A), which the figure supports; the value x 1.65 of convention B has no support in the figure.

**Deuteron** (only along the mean light-quark mass, z = (M_pi/138 MeV)^2): bound below z = 2.38 +- 0.29 (Weinberg) or 2.73 +- 0.31 (KSW); over both schemes and errors z* lies between 2.1 and 3.0, so the deuteron stays bound if the mean light-quark mass grows by less than about a factor of 2.6. The two schemes differ by 15 MeV in pion mass; the paper gives no values below the physical mass.

**Charges** (derived in the erratum of iteration 115, a property of the theory and not a coordinate of the map): standard assignment: hydrogen 0, deuterium 0; B - L admixture epsilon: 0 and epsilon; L_e - L_mu admixture epsilon: epsilon and epsilon.

**Combined.** Hydrogen stable and deuteron bound where the hydrogen condition holds (x, y) and z < z*, **under the assumption that the two conditions are independent**, which no source tests. Hydrogen is stable but marginal at alpha x 2.0 (Delta - m_e = 0.009 MeV), and the deuteron is bound up to about 2.4 to 2.7 times the physical light-quark mass.

## Reading

Two answers out of three are available with different status: the charge (derived, depends on the theory), the stability of hydrogen (a published model that agrees with its own figure to 4 to 16% and overstates the physical-point margin by 29%) and the deuteron along one axis (a published extrapolation with a stated uncertainty and an admitted systematic). The map says: **of the parameters of the family tested, hydrogen is lost by doubling alpha or by lowering the quark mass difference to 60% of its value, and the deuteron by raising the light-quark mass by a factor of about 2.5; the charge statements hold in every cell.** It does not say what happens when these change together, and it does not contain nuclear stability beyond the deuteron.

## Limits

The stability condition leaves the mean quark mass fixed and the deuteron condition leaves the quark-mass difference and alpha fixed; their joint dependence is unknown. The model of the splitting is linear and its coefficients carry the 17% to 29% error noted above. The deuteron result comes from an EFT extrapolation of two lattice masses at one lattice spacing; an earlier chiral-EFT paper with one ansatz (Baru et al., probe 158) predicts the opposite trend below the physical mass and the two are not reconciled here. The figure was read by eye (about 0.03). The map is in units of the QCD scale. Sources were read: the figure and the 2026 paper (pages 1 to 6); the Borsányi text only through its HTML introduction and captions.
