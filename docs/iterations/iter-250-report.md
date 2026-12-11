# Iteration 250 · analytic reduction of exact-angle 120 matching

Status: complete

The charged block is multiplied on the left by Dη = diag(e^{iη},1). Thus its left Gram matrix is exactly conjugated as Hη = Dη H0 Dη†. The eigenvalues and mixing angle stay fixed for a fixed base matrix, and the off-diagonal phase changes by η. In a refit, preserving the normalized diagonal difference and the combined off-diagonal phase preserves the charged rotation up to unphysical row phases. Whether a refit meets the quark and lepton gates is a separate calculation.

The charged rotation leaves the neutrino tau row unchanged. For alignment 120, Hνττ=2 exactly in the dimensionless normalization. Write r=rν and T3=(1−sin²θ23)(1−sin²θ13). E17 gives T2=5/6−T3. The two nonzero squared masses satisfy λ₂=rλ₃, hence λ₃=2/[5r/6+(1−r)T3]. Their product gives ε=λ₃√r/6 and their sum gives cosα=((1+r)λ₃−4−25ε²)/(8ε). There are two conjugate α solutions wherever |cosα|<1. The Majorana-relevant electron ratio then follows from the tau-row Takagi ratio as Ue2/Ue3=(Ve2/Ve3)(Uτ2/Uτ3)/(Vτ2/Vτ3), with V the Dirac part of PMNS in the standard convention. This uses all the exact central angles and the raw sign of δ, which the controls obtain by undoing the quark orientation convention.

At r=0.0308 the four pairings of signed α and raw δ give only two mass values, 2.996365842600 and 3.514685148168 meV. Both physical controls sit on the lower value. The upper value is a kinematic candidate, with no charged-sector witness inferred here.

In the finite continuation, 12 of 20 independently reconstructed attempts at signed η between 0.1° and 2° retained the exact-angle verification and gate. The largest mass change among those points was 1.45×10⁻¹¹ meV. The other attempts are numerical misses. The tau and charged-rotation equations are exact within the specified model; the continued fit paths supply finite witness evidence, not coverage of all physical matrices.

Reproduce with `python experiments/2026-12-11-iter250/tau_reduction.py`. [Full output](../../experiments/2026-12-11-iter250/output-tau.txt).
