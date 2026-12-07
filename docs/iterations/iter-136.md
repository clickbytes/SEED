# Iteration 136 plan (2026-12-07): is every Z6-compatible anomaly-free chiral set the observed skeleton?

Item 2 of the open work in [`../review-128.md`](../review-128.md) (section 7, "the Z6 property, registered"); lead 40. Written and committed before any run. The script `experiments/2026-12-07-iter136/z6_136.py` was written for this plan and **has not been run**; no count of a new space has been seen.

## Question

The review of iteration 128 (section 5, post hoc) found that, among the anomaly-free chiral sets of iteration 124 (up to 6 multiplets, six representation types, hypercharge k/6 with |k| <= 12), the only ones compatible with the Z6 quotient of SU(3) x SU(2) x U(1) have the observed skeleton: the generation (size 5) and the generation with one more colourless singlet (size 6), mirrors apart. This was seen after the fact in the space where it was found. The registered question: **does it survive in larger spaces chosen before the run?**

## Prior art (read before the plan)

- **Hucks, Phys. Rev. D 43, 2709 (1991)**, abstract only (OSTI record 5621340; the full text is behind a login and was not read). It reduces the global forms with the Standard Model's Lie algebra to four (SU(3) x SU(2) x U(1), U(3) x SU(2), SU(3) x U(2), S(U(3) x U(2))), favours S(U(3) x U(2)), and states that anomaly cancellation together with the hypercharge quantisation of S(U(3) x U(2)) "uniquely determines the ratios of the hypercharges in a standard quark-lepton family". That is a statement for a **fixed** skeleton (one standard family). S(U(3) x U(2)) is the Z6 quotient [memory; Tong 2017, the source of the condition used in review-128].
- **Herrero-Brocal, Perez-Soler, Vicente, arXiv 2512.14839** (read in full in the HTML version, v1). Gauge group U(3) x U(2) with two U(1) factors; fermions **assumed** in fundamentals or singlets; the anomaly equations then give the content of one generation plus a singlet and the observed hypercharges as a unique solution. No scan over other contents; S(U(3) x U(2)) mentioned only as giving the same results.
- One search for a scan over chiral contents with the Z6 condition found none (it found Davighi, Gripaios and Lohitsiri, arXiv 1910.11277, on global anomalies of the four global forms, and arXiv 2406.17850 on the four-fold ambiguity; neither read in full).

So the fixed-skeleton statement is known (Hucks). What this iteration tests, that the condition picks the skeleton among all chiral contents of a bounded space, was not found in what was read; it is called a recomputation in a defined space and no novelty is claimed.

## Spaces (fixed now)

Left-handed Weyl multiplets of SU(3) x SU(2) x U(1); hypercharge y = k/6, k an integer. Sets are multisets of multiplets, identified up to permutation and an overall sign of y, kept in primitive normalisation (the k have no common factor), chiral (no pair of conjugate multiplets, no real multiplet with k = 0), and anomaly-free: SU(3)^3, SU(3)^2 U(1), SU(2)^2 U(1), U(1)^3, gravitational U(1), and Witten's SU(2) condition (an even number of doublets, counting colour). The code is that of iteration 124 (`content124.py`), with its type list, coefficients and value range set per space.

| space | multiplet types | size | range of k |
|---|---|---|---|
| S1 | the six of iteration 124: (1,1), (1,2), (3,1), (3bar,1), (3,2), (3bar,2) | 7 | abs(k) <= 12 |
| S2 | the same six | 4, 5, 6 | abs(k) <= 18 |
| S3 | the six plus the SU(2) triplets (1,3), (3,3), (3bar,3) | 2 to 6 | abs(k) <= 12 |

Coefficient of SU(2)^2 U(1) for a triplet: Dynkin index 2 against 1/2 for a doublet (factor 4). A triplet does not enter Witten's condition. A colourless triplet with k = 0 is real and is excluded, as the sterile singlet is.

## Z6 compatibility (as in review-128, section 5)

In primitive normalisation, with either sign of y: every multiplet satisfies k = 3 z2 - 2 z3 (mod 6), where z2 = 1 for a doublet and 0 for a singlet or triplet (the centre of SU(2) acts on a triplet trivially), and z3 is the triality (0, 1, 2 for 1, 3, 3bar).

## Gates

- **Z-G0 (instrument).** The modified code reproduces review-128 in its space: 186, 4 and 2282 sets at sizes 4, 5, 6, of which 0, 2 and 2 are Z6-compatible. If not met, no result is read.
- **Z-G1 (planted).** The observed generation passes the Z6 rule and is recognised as the observed skeleton; moving e^c to k = 7 fails the rule; the triplet coefficients are (SU(3)^2 U(1), SU(2)^2 U(1), weight) = (0, 4, 3) for (1,3) and (3, 12, 9) for (3,3); k = 0 is excluded for (1,3) and kept for (3,3); (3,3) with (3bar,3) cancels SU(3)^3 and (3,3) alone does not. If not met, no result is read.
- **Z-1 (the registered question).** "Observed skeleton" means: after removing every colourless SU(2) singlet, the remaining multiplets are (3,2), (3bar,1), (3bar,1), (1,2), or the mirror (3bar,2), (3,1), (3,1), (1,2); and at least one colourless singlet is present. **Z-1 is met if, in each of S1, S2 and S3, every Z6-compatible set has the observed skeleton.** One Z6-compatible set with another skeleton in any space fails Z-1 and is printed.

## Reading, fixed now

- **Z-1 met in all three spaces:** lead 40 is supported in the stated spaces: within them, anomaly freedom, chirality and the Z6 quotient select the observed skeleton (with extra singlets allowed), not merely the observed hypercharges for a given skeleton. It moves lead 37 ("selected, not merely minimal") to yes **under that condition and in these spaces**. Not a finding (rule 16): the condition is a choice of global form, which is not measured; the spaces are bounded.
- **Z-1 failed:** lead 40 is narrowed to the space of iteration 124; the counter-examples are recorded with their skeletons and whether a Higgs doublet gives every fermion a mass.
- In either case the count of Z6-compatible sets with the observed skeleton is reported (how many hypercharge assignments of extra singlets survive), and whether each admits a Higgs mass for every fermion (reported, not gated; for triplets the Yukawa coupling doublet x triplet x Higgs is included).

## Limits stated now

- Sizes above 7 and other representations (octets, SU(2) quadruplets, sextets) are not covered.
- The ranges of k are finite; a counter-example with larger charges would not be seen.
- The Z6 condition is the one quoted from Tong in review-128 [memory for its derivation]; Hucks's full text was not read.
- Running time is unknown. If a space does not finish within three hours, it is reported as not run and Z-1 is read only on the spaces that finished, saying so.

## Records after the run

Report `iter-136-report.md`; probe row 177; summary item 55; lead 40 and lead 37 updated; review-128 item 2; README table, CHANGELOG, timeline.
