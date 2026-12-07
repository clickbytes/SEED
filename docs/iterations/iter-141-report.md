# Iteration 141 report (2026-12-07): branch Λ, steps Λ0.1 and Λ4

Plan: [`iter-141.md`](iter-141.md), committed before the recorded run. Script and output: `experiments/2026-12-07-iter141/conditions141.py`, `output-conditions141.txt`. Probe 181 (provisional). The sources read are listed in the plan (section Λ0.1): Holthausen, Lim and Lindner pages 1 to 6, Hamada, Kawai and Oda, Buttazzo et al. eq. 61 and Steudtner table 1.

## Result

Instrument (P-G0) met: RC-G0 as before; at the doubly critical point of iteration 140, λ = -0.00003, C1 asks 0 and C3 asks +0.00036 (both within 0.002).

At the measured point (λ(M_Pl) = -0.0106), within the window τ = 0.0136 (3σ on M_h):

| condition | λ it asks for | distance | met |
|---|---:|---:|---|
| C1 λ = 0 | 0 | 0.0106 | yes |
| C2 Veltman | +0.0202 | 0.0308 | no |
| C3 β_λ = 0 (one loop) | +0.0115 | 0.0221 | no |
| C5 γ_m = 0 | +0.0520 | 0.0626 | no |

**K_obs = 1 of 4**; with the window halved, 0. Described: at the measured Higgs mass, C1 is met at M_t = 170.80 GeV, the Veltman condition at M_t = 169.25 GeV (1.55 GeV lower), C3 and C5 at no top mass in 166 to 178 GeV.

Null (20,000 draws each, as iteration 134): K ≥ 1 in 799 draws under the uniform prior (p = 0.040, 4.6 bits) and 654 under the log-uniform prior (p = 0.033, 4.9 bits). Gates P-G1 and P-G2 (p < 0.01): **not met**. Reading fixed in advance: neither met but p is below 0.05 in both, so the outcome is "inconclusive", and what the statistic measures is only that one condition (λ = 0) is met, which is what iteration 134 and 140 already measure.

## What this says

H-Λ3 (several independent Planck-scale conditions hold at once) is **not supported**: of the four conditions of the 2012 list only λ = 0 is met at the measured point. The overlap of the bands that Holthausen et al. drew in 2012 reflects the widths of their bands (their RGE error band), not a coincidence at the measured point. This agrees with Hamada, Kawai and Oda's statement that no parameter set within two sigma makes the quartic and the bare mass vanish together. The Veltman condition is near (1.55 GeV in top mass, about 2σ of the iteration 140 budget): described, not a gate, and its two-loop form (the Hamada et al. condition at 169.8 GeV) was not transcribed.

## Limits

Not blind; τ is tied to an assumed 1.5 GeV theory uncertainty on M_h; C2, C3, C5 are tree-level or one-loop in the condition itself, as in the source; the stricter window gives K = 0 for the observed point and is therefore uninformative as a null; one analyst.
