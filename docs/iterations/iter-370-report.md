# Iteration 370 report · interval filter for operator alternatives

Status: complete

Probe 409 tested 116 operator/alignment/orientation charts at the second exact 317 target. It discarded **28 complete charts**, corresponding to the same seven of 29 scale classes in both alignments and both orientations. The remaining 22 classes retain unresolved boxes and are not certified feasible or excluded.

The seven discarded operator representatives are \((9/2,1/6,9)\), \((9/2,1/2,9/2)\), \((3,1/2,2)\), \((3,2/3,3/2)\), \((6,2,2)\), \((3,6,1/6)\) and \((9/2,9,1/6)\).

Write \(H_0\) for the bare charged Gram and \(H=I-P+(r_d/Q)^2P\) for the target charged Gram normalized to largest eigenvalue one. The positive factor, up to scale and transpose convention, is proportional to \(W=H+\sqrt{\det H_0\det H}\,H_0^{-1}\), by the two-by-two positive square-root identity. The heavy limit requires \(\lambda_{\max}(W)/\lambda_{\min}(W)\leq\sqrt5\). For the reconstructed light down matrix \(D\), the necessary down singular-value ratio obeys \(\operatorname{tr}(DD^\dagger)=(r_d+1/r_d)|\det D|\). Its heavy eigenprojector gives the first-row CKM condition through the inverse equation that is linear in \(\sin^2\theta_d\) and \(\sin\theta_d\cos\theta_d\sin\phi_d\). Clearing the positive denominator keeps that condition interval-safe. A box was dropped for CKM only if every one of the four up-sign choices failed.

The arithmetic was rounded outward at each operation over the closed chart box, with the archived numerical projector, up coefficients, and chart bounds padded by 10⁻¹². The result is conditional on those input enclosures and the fixed 317 projector branches. No proof is claimed for a different projector branch or outside the original chart. All six archived verified points satisfy the interval equations at their independently replayed exact CKM coordinate, and the known viable operator retains boxes. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter370/operator_intervals.py`. [Full output](../../experiments/2026-12-11-iter370/output-operator-intervals.txt).
