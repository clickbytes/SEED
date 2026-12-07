# Iteration 136 report (2026-12-07): is every Z6-compatible anomaly-free chiral set the observed skeleton?

Plan: [`iter-136.md`](iter-136.md), committed and pushed before the run (commit 8cf6825); the script was run once, after the plan. Script and output: `experiments/2026-12-07-iter136/z6_136.py`, `output-z6_136.txt`. Probe 177. Review-128 item 2; lead 40.

## Instrument (both gates met)

- **Z-G0.** The modified code reproduces review-128 in its own space: 186, 4 and 2282 sets at sizes 4, 5, 6, of which 0, 2 and 2 are Z6-compatible.
- **Z-G1.** All planted checks pass: the Z6 rule on the observed generation and on a broken copy, the triplet coefficients (0, 4, 3) and (3, 12, 9), the exclusion of the real triplet at k = 0, and the SU(3)^3 anomaly of (3,3).

## Result: Z-1 not met

| space | sizes | anomaly-free chiral sets | Z6-compatible | observed skeleton (+ singlets) | other skeletons |
|---|---|---|---|---|---|
| S1: six types, abs(k) <= 12 | 7 | 741 | 4 | 0 | **4** |
| S2: six types, abs(k) <= 18 | 4, 5, 6 | 410, 4, 7030 | 0, 2, 6 | 0, 2, 6 | 0 |
| S3: six types and three triplets, abs(k) <= 12 | 2 to 6 | 0, 0, 287, 12, 7666 | 0, 0, 0, 4, 8 | 0, 0, 0, 2, 2 | **0, 0, 0, 2, 6** |

Counts of sets are up to the overall sign of y; mirrors (3 <-> 3bar) are counted separately, so every count of Z6-compatible sets is two mirror images per set.

- **S2 agrees with lead 40:** with charges up to 18/6 and up to 6 multiplets, every Z6-compatible set is the observed generation, alone (size 5) or with one more colourless singlet (size 6: six sets, three up to mirrors; these are the skeleton with a right-handed neutrino, with hypercharges shifted along B - L as in the erratum of iteration 115, not the observed charges: for example (1,1)-12 (1,1)+6 (1,2)+3 (3bar,1)-8 (3bar,1)+10 (3,2)-1; each admits a Higgs mass for every fermion).
- **S1 fails it:** at size 7 there are two Z6-compatible sets up to mirrors with other skeletons, e.g. (1,1)-6 (1,2)+3 (3,1)-8 (3,1)+10 (3,2)+1 (3bar,2)-7 (3bar,2)+5. None of them lets one Higgs doublet give every fermion a mass.
- **S3 fails it already at size 5:** (1,2)-9, (3,1)+2, (3,1)+8, (3bar,2)-5, (1,3)+6 is anomaly-free, chiral and Z6-compatible, and **one Higgs doublet (k = 3) gives every fermion a mass**. Checked by hand independently of the enumeration code: every anomaly vanishes, 4 doublets. Its charges after symmetry breaking (with Y_H = 1/2): a quark doublet of charges -4/3 and -1/3, quark singlets of -1/3 and -4/3, a lepton doublet of 2 and 1, and a lepton triplet of 0, -1 and -2. Colourless states have integer charges, which is what the Z6 quotient demands; the observed charges are not reproduced. At size 6 there are three more up to mirrors, none with a Higgs mass for every fermion.

## Reading (as fixed in the plan)

Z-1 failed. **Lead 40 is narrowed to the space of iteration 124 and to S2:** the Z6 quotient selects the observed skeleton among sets of up to six multiplets of the six types of iteration 124 (charges up to 18/6), and not when a seventh multiplet or an SU(2) triplet is allowed. With triplets it fails at the size of one generation, even with the extra requirement (post hoc) that one Higgs doublet gives every fermion a mass. Lead 37 ("selected, not merely minimal") stays at no. The known statement (Hucks 1991: for a fixed standard family, anomaly cancellation and the Z6 quantisation fix the hypercharge ratios) is not touched by this result.

## Post hoc (no gate)

- The Z6 condition amounts to integer electric charges for colourless states with fractional ones in thirds for quarks; the counter-example of size 5 satisfies it with exotic charges. Whatever selects the observed charges among these sets is not the global form of the group.
- The observed generation and the triplet set of size 5 are the only Z6-compatible sets of size 5 in S3, and both admit a Higgs mass for every fermion; a further property that would separate them (for example, a neutral bound state of three quarks with an electron, as in iteration 115) was not registered and is not tested here.

## Limits

Sizes above 7 and other representations (octets, quadruplets, sextets) are not covered; ranges of k are finite. The Z6 condition is the one quoted from Tong in review-128; Hucks's full text was not read (login).
