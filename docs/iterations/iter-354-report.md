# Iteration 354 report · direct CKM-common inverse

Status: complete

Probe 393 fixed the 317 second crossing, with the original splittings and phase 255°. For identical up signs and mirror, the two squared modulus equations in 198/297 fix the two continuous down-rotation coordinates. One common \((|V_{us}|,|V_{td}/V_{ts}|)\) therefore sets the full physical CKM matrix for both alignments. The inverse then uses separate \((r_d,y,z)\) coordinates per alignment to reconstruct the rank-one down-sector factor. Two real equations per alignment fix its charged light projector. The full projector, neutrino kinematics, CKM quantities, gates and heavy ratios were independently replayed. Each archived point was reconstructed from its original individual CKM coordinates before imposing their shared values.

| Common up signs | Best attained joint score | Exact CKM and neutrino endpoints | Feasible endpoints |
|---|---:|---:|---:|
| (+,−) | 2.2158880688 | 3/3 | 0/3 |
| (−,−) | 2.2159141473 | 3/3 | 0/3 |

The score is the largest of the two full gates and the two heavy ratios divided by two. At the best endpoint, the approximate full gates were 2.2159 and 1.0000, and heavy ratios were 2.226 and 2.324. Both fail the original heavy cap. All three raw CKM contrasts are zero to floating-point precision by direct replay. This distinguishes exact CKM equality on the fixed-neutrino manifold from equality compatible with the original physical inequalities. The searches are local, restricted to the two archived same-sign cases and mirror +1, and do not exclude unlike signs or unsearched branches.

Within this conditional CKM ansatz, \(\alpha\), \(\gamma\), \(J\), and other rephasing invariants add no adjustable coordinate after the common moduli are prescribed. This does not make their measured intervals irrelevant. Their gates restrict the permitted shared moduli, and a statistical interpretation would require modeling any joint measurement correlations. The charged projector and heavy/mass-ratio limits couple this restricted quark space to the lepton target rather than providing independent quark evidence. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter354/common_inverse.py`. [Full output](../../experiments/2026-12-11-iter354/output-common-inverse.txt).
