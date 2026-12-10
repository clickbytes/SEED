# Iteration 206 · solve the shared-factor double mass ratio before searching

Probe 245. Perform an independent search for the opposite leptonic CP half-circle at zero matching mismatch, using the three retained components of [199](iter-199-report.md) and their previous bounds. Instead of sampling the real seed entry z, condition directly on the charged and down double mass ratio Q. For the seed D0=[[0,z],[y,1]] and its real partner E0=[[0,cy*y],[cz*z,cx]], use C=D0^−T E0=[[cz,(cx−cy)/z],[0,cy]]. The squared-mass matrix of charged leptons is, up to a common scale, Cᵀ Hᵀ C, where H is the conditioned down Hermitian matrix of [198](iter-198.md), normalized so its eigenvalues are r_d² and 1.

Put p=cy cz and t=(cx−cy)/z. Since the trace of the normalized charged matrix must equal p(Q+r_d²/Q), solve

    H11 t² + 2 cy Re(H12) t + cz² H11 + cy² H22 − p(Q+r_d²/Q) = 0.

Retain both real roots and enforce the original bounds on z and the shared mixing |B|/M. Use the existing forward evaluator to verify conditioned CKM and Q inputs to 1e-10. Run zero mismatch only, with the original joint gate, all Q values in [10.25,10.91] and both leptonic half-circles separately. Use three seeds 20601–20603, 80 population and 240 iterations with factor 0.70 and crossover 0.85 per operator component, root and half-circle. Include a reconstruction of each earlier feasible witness as a positive control for the inverse. Report feasible parameter witnesses, or finite-search margins when no point passes. The reparameterization does not establish a global exclusion or independent evidence.
