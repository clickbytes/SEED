# Iteration 385 report · down-ratio contractor and oriented J

Status: complete

Probe 424 tested the 15 unresolved scale classes at the second exact 317 target, over both alignments and orientations. At the same depth and subdivision order as 380, the new tests removed **19,745 additional terminal boxes** across 60 paired charts. No further class was entirely excluded. For the nearest alternate \((9/2,3,2/3)\), the four survivor counts fell from 1,762–1,777 to 1,399–1,488. All six archived verified controls passed both original CKM row checks and the new interval and orientation conditions.

The down-ratio contractor computes \(T=\operatorname{tr}(DD^\dagger)/|\det D|\) wherever the determinant enclosure is strictly positive and uses the physical branch \(r_d=2/(T+\sqrt{T^2-4})\). This encloses the only smaller singular ratio at a given \(T\), so intersecting it with the original \(Q\)-induced interval cannot remove a valid point. The certified original heavy inequality is retained. The strict CKM orientation uses \(J=\Im(V_{us}V_{cb}\bar V_{ub}\bar V_{cs})\). In the decoder convention the first up-column is imaginary and the next two real. Expansion then makes \(J\) proportional to the real part of the down Gram off-diagonal divided by its positive eigenvalue gap, with the proportionality given by the fixed up rotation. The same up-sign choice must satisfy the two modulus rows and the strict orientation.

This is a necessary interval filter, not an enforcement of all CKM angle magnitudes or a claim that retained boxes are feasible. The conclusion is conditional on the original interval inputs, chart and projector branches as in 370. Fourteen classes remain excluded by the earlier passes, and 15 remain unresolved. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter385/contracted_orientation.py`. [Full output](../../experiments/2026-12-11-iter385/output-contracted-orientation.txt).
