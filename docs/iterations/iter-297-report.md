# Iteration 297 · conditional CKM invariants at a common neutrino point

Status: complete

The three chosen invariants are not additional independent coordinates of the restricted CKM ansatz. With the up rotation and mirror sign fixed, let p=sin²θd and x=sinθd cosθd sinφ. Equations already used by the inverse chart are linear in (p,x) after squaring |Vus| and converting R=|Vtd/Vts| into |Vtd|² via its row normalization. Once (p,x) are determined, the fixed mirror fixes the remaining cosine sign. The reconstructed down rotation then determines the entire CKM matrix up to unphysical rephasings. This is an analytic statement conditional on the fixed up rotation and mirror, where the 2×2 system is nonsingular.

At the six independently verified 102/120 points for shared rν=0.0297 from 292, the direct SVD and the two-coordinate reconstruction agree within 1.1×10⁻¹⁴ in the five recorded quantities. The conditioning Jacobian has two singular values, approximately 3.40–3.41 and 0.323–0.324. The finite-difference derivatives at both steps give stable dependent sensitivities. In the best fitted (+,−) pair the remaining 102-minus-120 differences are 7.7472×10⁻⁸ in |J|, 4.9921×10⁻⁵ in |Vcs|, and −0.00312955° in the specified signed quartet phase. Each is the result of the small remaining fitted-coordinate discrepancy. None establishes a new model parameter or a model-specific prediction independent of the two conditioning coordinates.

A separate experiment can measure a redundant invariant with independent errors and improve a consistency test of this restricted relation. Such a measurement would need an explicit joint error model. It is not equivalent to finding a third adjustable CKM direction or an independent held-out observable outside the chosen ansatz.

Reproduce with `python experiments/2026-12-11-iter297/ckm_invariants.py`. [Full output](../../experiments/2026-12-11-iter297/output-invariants.txt).
