# Iteration 371 · analytic protection of eμ for small phase changes

Status: complete

Let c_ai=U_ei U_μi for alignment a, G₀=|M_eμ,120|−|M_eμ,102| at m1=0, and W_i be the sum of |c_ai| over both alignments. For all m1 in [0,b] and arbitrary first-column phase, the reverse triangle inequality gives

`G ≥ G₀ − W1 b − W2 (m2_hi−m2_0) − W3 (m3_hi−m3_0) − 2 W2 m2_hi sin(θ/2)`,

where m_i_hi=√(m_i_0²+b²) and θ in [0,π] bounds each inherited relative-phase displacement. This does not impose |M_ee|=3 meV and therefore also holds under that extra condition. It fixes the two mixing anchors and exact splittings.

Taking the more conservative value across the two anchors gives a positive lower bound of 1.80 meV for b=1 meV and θ=30°, 1.63 meV for b=3 meV and θ=15°, and 0.748 meV for b=5 meV and θ=5° (rounded downward). The wider 5 meV / 15° test is inconclusive, not a counterexample. Deterministic direct matrix controls satisfy the bound. The uniformity is in the perturbations at the two fixed anchors, not in oscillation parameters, other texture deformations or an external confidence region.

Reproduce with `python experiments/2026-12-11-iter371/bound.py`. [Full output](../../experiments/2026-12-11-iter371/output-bound.txt).
