# Iteration 195 · a finite lower bound on the phase that needs compensation

The [registered certificate](iter-195.md) excludes every charged-lepton correction phase lying within 45° of 0 or π for both reduced CSD2 alignments. It covers the whole splitting-ratio interval, all neutrino phases and the relaxed charged-lepton sine interval [0,0.10]. The charged-lepton double mass ratio is omitted, as in 194. The true quark-constrained set is therefore a subset of the tested region.

| Neighborhood half-width | 102 boxes visited | 120 boxes visited | Unresolved boxes |
|---:|---:|---:|---:|
| 15° | 554 | 864 | 0 |
| 30° | 750 | 1,300 | 0 |
| 45° | 1,464 | 2,652 | 0 |

Conjugation accounts for negative sin γ. Both signs of cos γ and sin α are checked explicitly. All 32,768 random SVD comparisons passed. The interval upper bounds invalidate at least one mixing constraint in every final box. The numerical 61° and 80° witnesses from [193](iter-193-report.md) remain upper bounds on the minimum required distances actually found, while 45° is now a certified lower bound in the reduced box.

In the displayed determinant relation of 193, either real determinant sign puts the zero-strong-CP point at one of the two excluded centres. A compensating phase must therefore cancel a wrapped contribution of more than π/4 radians in this benchmark, up to convention signs. This does not predict the residual QCD angle after that cancellation. It sets a target for a physical axion or determinant mechanism and removes small compensating-phase corrections from this search. No new evidence bits or sealed row are assigned.

Run `python experiments/2026-12-11-iter195/phase_bound.py`. [Full output](../../experiments/2026-12-11-iter195/output-bound.txt).
