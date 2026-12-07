# Iteration 129 plan (2026-12-07): prior art for the Higgs-vev window, read and set next to iteration 127

Item 1 of [`../review-128.md`](../review-128.md), section 7. Written after the papers were read and before the script was run; the numbers below marked "expected" were worked out by hand while reading, so nothing here is blind. **Post hoc reconciliation, no result for `findings/`.**

## Read (2026-12-07)

| source | read |
|---|---|
| Damour and Donoghue, arXiv 0712.2968 | full text (22 pages) |
| Agrawal, Barr, Donoghue and Seckel, hep-ph/9707380 | abstract, section 3 (negative mass parameter), sections 5 and 6; sections 1, 2, 4 and the appendix not read |
| Jeltema and Sher, hep-ph/9905494 | full text (9 pages) |
| Jaffe, Jenkins and Kimchi, arXiv 0809.1647 | abstract and the passages on the deuteron (text search); the rest not read |
| Donoghue, Dutta, Ross and Tegmark, arXiv 0903.1024 | abstract and equation 6 only |
| Adams, arXiv 1902.03928 | section 2.2 (light quark masses and the Higgs parameters, pages 17 to 25); the rest not read |
| Geng and Marshak, preprint VPI-IHEP-88/5 (the preprint of Phys. Rev. D 39, 693), public scan in the KEK library, found through its INSPIRE record | full text (14 pages; several displayed equations are lost in the scan's text layer) |

Minahan, Ramond and Warner (1990): no public copy exists (the INSPIRE record lists no scan; the open-access index lists the article as closed); it stays at abstract level.

## What the script will do

`experiments/2026-12-07-iter129/window129.py`.

1. **Controls of the reading** (a published number must come out of the published inputs):
   - C1 Damour and Donoghue's lower edge: hydrogen stable iff Z0 (m_d - m_u) - eps - m_e > 0 with Z0 (m_d - m_u) = 1.293 + eps, eps = 0.5 MeV, all masses proportional to v. Expected 0.39.
   - C2 Agrawal et al., equation 3: the deuteron decays weakly at v/v0 = (3.9 + a)/(2.5 + a), a = 5.5 and 1.3 MeV. Expected 1.2 and 1.4. It unbinds at 1 + 2.2/a. Expected 1.4 and 2.7.
   - C3 Adams, equation 21: 0.40 < m_d/m_d0 < 2.7 from eps = 1.7 MeV, B = 10 MeV, f = 0.107, m_d0 = 4.7 MeV (the value of m_d0 is my assumption; if 0.40 and 2.7 do not come out, the control is reported as not reproduced).
   - Gate: C1 and C2 within 0.02 of the printed values.
2. **The lower edge**: the same condition with the electromagnetic part of the neutron-proton splitting taken as 0.5 MeV (Damour and Donoghue), 1.00 MeV (model M1 of iteration 127) and 0.868 MeV (M2). Question: is the difference between 0.39 and our 0.50 to 0.53 this one input?
3. **A condition that iterations 125 and 127 did not ask**: the deuteron is stable against d -> p p e nu only if its binding energy exceeds m_n - m_p - m_e (Agrawal et al., section 3; Jaffe et al.; Adams, equation 16). Along the line D1 of iteration 127, with models M1 and M2 and with the binding energy (a) fixed at 2.2246 MeV and (b) falling linearly to zero at the thresholds z* = 2.38 and 2.73 of iteration 127 (the linear form is the assumption of Agrawal et al., not a result). Output: the value of the vev multiplier at which the weak decay opens.
4. **One table**: every edge, its criterion, its source, its inputs.

## Reading fixed in advance

- If the weak-decay edge lies below the "deuteron bound" edge of iteration 127 (2.4 to 2.7), the upper edge quoted by iteration 127 is not the first condition to fail for the deuteron, and its report and summary item 46 are corrected.
- The disagreement between "heavy nuclei unbind at 1.36 +- 0.14" (Damour and Donoghue) and "the deuteron stays bound up to 2.4 to 2.7" (the lattice-based thresholds used in iteration 127) is recorded as a disagreement between sources. This iteration cannot settle it.
- No probability and no statement about habitability.
