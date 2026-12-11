# Iteration 357 report · unlike-sign CKM geometry

Status: complete

Probe 396 examined all six unlike-sign pairings of verified original 317 points at the second exact crossing. The down diagonalizer rotates columns 1 and 2 only. The third column is therefore fixed by the up rotation, and all four up sign choices give the same three third-column moduli in the decoder, numerically (0.00375, 0.03890, 0.999236071957).

In the standard CKM parametrization, the third column fixes \(s_{13}\) and \(s_{23}\), and shared \(|V_{us}|\) then fixes \(s_{12}\). Row normalization gives \(|V_{td}|^2=(1-|V_{tb}|^2)R^2/(1+R^2)\) with \(R=|V_{td}/V_{ts}|\). In \(|V_{td}|^2=|s_{12}s_{23}-c_{12}c_{23}s_{13}e^{i\delta}|^2\), the \(\cos\delta\) coefficient is nonzero for the original ranges. Thus shared moduli fix \(\cos\delta\) regardless of the discrete signs. Equal strict signs of \(J\) select the same physical CKM matrix up to rephasing. Opposite strict signs select conjugate but inequivalent matrices. This gives an exact signed-invariant obstruction in the latter case, not an obstruction to equality of the existing CP-even gates on \(\alpha\), \(\gamma\) and \(R\).

The two unlike-first-sign pairs with second sign − had the same positive \(J\) orientation. The other four unlike-sign pairs had opposite orientations. The 81×81 check of the original shared modulus rectangle found 4,479 points per pair compatible with both sets of quark-angle and ratio gates and orientation. Across this grid, all CKM moduli agreed to 1.9×10⁻¹⁵, and absolute \(\alpha\) and \(\gamma\) to 1.9×10⁻¹³ degrees. The opposite-orientation pairs had sampled signed \(J\) separation at least 5.6425×10⁻⁵, not a certified uniform numerical bound. The strict-sign obstruction does not rely on that grid minimum.

The grid does not impose the full charged-projector, mass-ratio or heavy constraints. It proves neither existence nor global exclusion of a complete pair. It shows which matching questions can be decided by CKM geometry alone and which require the coupled lepton/down inverse. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter357/unlike_geometry.py`. [Full output](../../experiments/2026-12-11-iter357/output-unlike-geometry.txt).
