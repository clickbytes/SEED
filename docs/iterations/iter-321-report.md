# Iteration 321 · fixed-phase reactor gate edge

Status: complete

At the reactor gate edge sin²θ13=0.02134, the registered (+,−) branch attains shared Δm²₂₁=7.456619444×10⁻⁵ eV², with δ=255°, Δm²₃₁=0.002514 eV² and |M_ee|=3 meV. Both fits pass numerical replay at the gate edge, with the reactor gate exactly saturated analytically. The intended interior checks at 0.02135 and 0.02139 both pass with positive margin. At 0.02133 and 0.02129 the reactor term by itself gives 1.00877 and 1.04386, above the ceiling 1. The nearby solar splitting increases as the reactor angle decreases at all five sampled points.

This identifies what causes the nearby upper-solar obstruction on the sampled branch. Even the analytic reactor bound does not certify uniqueness of the branch or a globally monotone map to the solar splitting.

Reproduce with `python experiments/2026-12-11-iter321/gate_edge.py`. [Full output](../../experiments/2026-12-11-iter321/output-edge.txt).
