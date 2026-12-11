# Iteration 305 · exact shared target with δ = 255°

Status: complete

Of five sampled reactor-angle targets, the point sin²θ13=0.02157 produced four passing 102 completions and two passing 120 completions under the original geometry, orientation, full gate, and heavy mixing cap. For the common operator (3, 4.5, 1/6) and signs (+,−), the gate measures are 0.97960960 and 0.99452477 respectively, against a ceiling of 1. The shared neutrino target is δ=255°, sin²θ12=0.3171199062, sin²θ23=0.4443196065, Δm²₃₁=0.002508386179 eV², Δm²₂₁=0.00007449906952 eV² and |M_ee|=3 meV. The target passes the checked NuFIT scalar margins and JUNO solar interval.

The other sampled reactor targets did not yield a verified pair. This demonstrates that relaxing the reactor angle, relative to 302, recovers a pointwise overlap. It does not show a continuous feasible interval or joint statistical preference. The optimizer's solve routine performs the forward gate and neutrino checks on all physical candidates. A separate input-to-observable replay is assigned to 306.

Reproduce with `python experiments/2026-12-11-iter305/reactor_scan.py`. [Full output](../../experiments/2026-12-11-iter305/output-reactor.txt).
