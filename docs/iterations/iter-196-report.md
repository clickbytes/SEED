# Iteration 196 · one shared vectorlike fit passes at tree level

The [registered shared-factor test](iter-196.md) found a feasible CSD2-120 point. For the 4,096 full-matrix controls, the heavy-mass approximation agreed with both light singular values to relative error at most 1.57×10⁻⁹. The full determinant stayed real and the combined up and down determinant positive. At zero mixing the down and charged-lepton blocks returned to the starting real form. [Nelson–Barr decoupling](https://scoap3-prod-backend.s3.cern.ch/media/files/90967/10.1016/j.physletb.2024.139222.pdf) · [Unified vectorlike example](https://arxiv.org/abs/1802.08109).

| Alignment | Feasible seeded fits | Best gate | Most limiting coordinate at best point |
|---|---:|---:|---|
| 102 | 0/4 | 1.56346 | quark–lepton double mass ratio |
| 120 | 1/4 | 0.95967 | atmospheric squared sine |

The 120 witness has |B|/M=1.6285. It gives |Vus|=0.222367, yd/ys=0.0487032, Q=10.82154 and squared neutrino sines (0.321305, 0.439291, 0.0234913), all inside the registered ranges. Its held-out quark outputs are α=79.7298°, γ=75.6791° and |Vtd/Vts|=0.223364. These are outputs of one witness, so the model need not constrain them to those values. The shared vectorlike block changes the premises of E18, which tests the earlier fixed quark texture without this factor.

The result shows tree-level compatibility of the tested effective ansatz in one branch. It leaves radiative strong CP, a full unified embedding and the experimental held-out ranges unresolved. The 102 failure is numerical only. Next test the joint range of held-out quantities over the feasible continuum before attributing any predictive power to the extra parameters. No evidence bits or sealed row are assigned.

Run `python experiments/2026-12-11-iter196/shared_factor.py`. [Full output](../../experiments/2026-12-11-iter196/output-shared.txt).
