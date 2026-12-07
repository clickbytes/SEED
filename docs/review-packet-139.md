# Packet for an outside reader (2026-12-07, after iteration 138)

Item 6 of [`review-128.md`](review-128.md): about 120 iterations have had no outside reader, and the two outside reviews so far found at least eight substantive errors in five documents. This page is what the owner gives to a different model or a person. **The reader gets only the files listed and this page, not the conversation.** Findings go to `docs/negatives.md` and to the records they correct, with the reader named only as "outside reader".

## What to paste, in this order

**Part A, iteration 134 (near-criticality of the Higgs):**
1. `docs/iterations/iter-134.md` (the plan, committed before the run)
2. `docs/iterations/iter-134-report.md`
3. `experiments/2026-12-07-iter134/rge134.py` and `crit134.py`
4. `experiments/2026-12-07-iter134/output-crit134.txt`

**Part B, iteration 136 (the Z6 quotient against the fermion content):**
1. `docs/iterations/iter-136.md` (the plan)
2. `docs/iterations/iter-136-report.md`
3. `experiments/2026-12-07-iter136/z6_136.py` and `experiments/2026-12-07-iter124/content124.py`
4. `experiments/2026-12-07-iter136/output-z6_136.txt`

## Instruction for the reader (paste as is)

> You are reviewing a computation by someone else. Assume it may be wrong. For every claim in the report, say whether the script and output support it, and list errors in order of importance: physics errors, then code that does not do what the plan says, then statistics, then wording that claims more than the result. Quote the line you object to. If you cannot check something without a source you do not have, say so instead of guessing. Do not praise.

## Questions the reader should answer

**Part A**
1. Are the three-loop beta functions in `rge134.py` those of Buttazzo et al. (arXiv 1307.3536, appendix B)? The script reproduces their lambda(M_Pl) = -0.0143 to 0.0001; is that agreement enough to trust the coefficients, or could compensating errors give it?
2. The matching at mu = M_t is scaled with M_t and M_h away from the paper's point. Does that bias lambda(M_Pl) for masses far from 173 and 125 GeV, and does the bias matter for the null (priors uniform in 50 to 300 GeV and log-uniform in 10 to 1000 GeV)?
3. The closeness statistic and its threshold: were they fixed in the plan before the run, and is "as close as observed" defined the same way in the plan, the script and the report?
4. Is "a top pole mass of 170.8 GeV would make lambda(M_Pl) = 0" stated with the right caveat about the Monte Carlo mass against the pole mass?
5. Is p = 0.0012 / 0.00025 described honestly given that near-criticality was known before the test (not blind)?

**Part B**
6. Is the Z6 condition k = 3 z2 - 2 z3 (mod 6), in primitive normalisation and with either sign of y, the right test of compatibility with (SU(3) x SU(2) x U(1))/Z6, including for SU(2) triplets (z2 = 0)?
7. Are the anomaly coefficients for triplets right (SU(2)^2 U(1) weight 4 times that of a doublet; no contribution to Witten's condition), and is excluding the colourless triplet at k = 0 as "not chiral" right?
8. Check the counter-example (1,2)-9, (3,1)+2, (3,1)+8, (3bar,2)-5, (1,3)+6 by hand: anomalies, Z6, chirality, and the claim that one Higgs doublet with k = 3 gives every fermion a mass (doublet x triplet x Higgs included).
9. Does primitive normalisation plus "either sign" miss Z6-compatible sets that need a different normalisation (a common factor), so that the counts are wrong?
10. Does the report claim anything beyond the registered gate (for example about Hucks 1991, read only in abstract)?

## What happens with the answers

Each error found is checked against the script; if it holds, the record is corrected in the same pull request as an erratum, and the reader's question and the verdict go to a new probe row. Points the reader could not check stay listed as unchecked.
