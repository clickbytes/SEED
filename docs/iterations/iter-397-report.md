# Iteration 397 · identical full matrices in rank-three extension

Status: complete

After row rephasing the two fixed PMNS targets agree up to column phases. For the entire mass matrices to coincide, their two relative Majorana phases must therefore be common. The ee magnitude condition reduces the common massive-column phase to closed cosine arcs. The maximum wrapped displacement from the two archived phases is piecewise linear on these arcs, so it suffices to test arc endpoints, bisectors and angular cusps. The unrestricted lightest-column phase is then reconstructed by circle intersection.

At m1=3 or 5 meV the smallest allowed displacement for equality of the whole mass matrix is 83.44° at the 255° anchor and 84.63° at the 257.5° anchor. For m1=0.5 and 1 meV the required displacements are larger in these cases. All eight solutions give complex matrices agreeing within 5.49×10⁻¹³ meV after the row rephasing, with the original splittings and |M_ee|=3 meV. Thus equality of only ee and eμ at smaller shifts does not imply equality of the whole matrix. This construction lies outside the original SEED texture and assumes the two fixed oscillation anchors and the stated mass slices.

Reproduce with `python experiments/2026-12-11-iter397/common_matrix.py`. [Full output](../../experiments/2026-12-11-iter397/output-common-matrix.txt).
