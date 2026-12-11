# Iteration 300 · eigenvalue-sector redundancy and an overall scale

Status: complete

The shared projection cancels from the determinant-product ratio: |det E|/|det D| = |det E0|/|det D0| = C = |cy cz|. Let rd=yd/ys and Q=rd×yμ/ye, both present in the existing gate. Then ye/yμ=rd/Q, yμ/ys=√(CQ), ye/yd=√(C/Q), and Tr(EE†)/Tr(DD†)=CQ[1+(rd/Q)²]/[1+rd²]. Thus all singular-value spectra modulo one shared normalization are fixed by rd, Q and the operator. This conclusion requires the common-relative-normalization convention of the matrices. An independent relative Yukawa normalization would enter the cross-sector ratios and has not been specified by this fit.

The six saved physical points reproduce the formulas by direct SVD. In the best matched-sign pair, C=0.75, yμ/ys=2.772634 and 2.807925, and ye/yd=0.270501 and 0.267101 for 102 and 120, respectively. Their rd differs by less than 2×10⁻¹⁴. Their measured-in-the-fit Q difference accounts for these spectral contrasts. Projected invariant derivative norms along the spectral-gate kernel were below 1.3×10⁻⁹ at both finite-difference steps.

The larger down singular value relative to the bare D0,22=1 entry is an ungated **internal normalization**. It differs by 0.0587173 in the same pair (0.6115452 versus 0.5528278). The two spectral-gate coordinates give rank two and this scale raises the rank to three. Even after fixing the four quark/eigenvalue coordinates |Vus|, |Vtd/Vts|, rd and Q, the scale has a nonzero local tangent norm of about 0.512–0.620. Adding the pinned leptonic angles produces full rank five at all six tested points, with minimum smallest singular value about 0.09381 in the stated log coordinates. This is local numerical evidence that the internal scale need not remain free once the entire fit is pinned exactly. Using it as an external discriminator requires a separately specified common high-scale normalization and matching prescription.

Reproduce with `python experiments/2026-12-11-iter300/spectra.py`. [Full output](../../experiments/2026-12-11-iter300/output-spectra.txt).
