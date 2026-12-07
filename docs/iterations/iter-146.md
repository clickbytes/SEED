# Iteration 146 plan (2026-12-07): lead 43 sharpened, the critical top mass with the full matching of Buttazzo et al.

Branch plan: [`../plan-lambda.md`](../plan-lambda.md) (the main path since PR #159). Follows iterations 140 and 144. Committed before the run. Probe 186.

## Why

Iterations 134 to 145 started the running from μ = 173.34 GeV with y_t scaled in proportion to M_t and λ in proportion to M_h² (tree-level scaling). The critical top mass came out at 170.81 GeV, against 171.04 from eq. 61 of Buttazzo et al. at the same inputs. The difference is the size of the uncertainty that iteration 140 had to assume (0.3 GeV). This step replaces the scaling with the published fits and puts the matching uncertainty in the budget explicitly, so the prediction for the watch list has a stated error.

## What was read (arXiv 1307.3536 v4, HTML rendering, section 3, by a page-reading agent; not checked against the printed PDF)

At μ = M_t (MS-bar), with ΔM_t = M_t/GeV - 173.34, ΔM_h = M_h/GeV - 125.15, Δ3 = (α3(M_Z) - 0.1184)/0.0007, ΔW = (M_W - 80.384 GeV)/0.014 GeV:
- eq. 55: λ = 0.12604 + 0.00206 ΔM_h - 0.00004 ΔM_t ± 0.00030 (th)
- eq. 57: y_t = 0.93690 + 0.00556 ΔM_t - 0.00042 Δ3 ± 0.00050 (th)
- eq. 58: g2 = 0.64779 + 0.00004 ΔM_t + 0.00011 ΔW
- eq. 59: g_Y = 0.35830 + 0.00011 ΔM_t - 0.00020 ΔW
- eq. 60: g3 = 1.1666 + 0.00314 Δ3 - 0.00046 ΔM_t
- eq. 61: λ(M_Pl) = -0.0143 - 0.0066 ΔM_t + 0.0018 Δ3 + 0.0029 ΔM_h (no error printed)
- Table 2: the top mass carries ± 0.3 GeV (th), the non-perturbative relation between the measured and the pole mass.

## Instrument

`rge134.py` unchanged (three loops), started at μ = M_t (not at 173.34) with the couplings of eq. 55 to 60, g1 = sqrt(5/3) g_Y. Inputs: M_h = 125.20 ± 0.11 GeV (as in iteration 140), α_s = 0.1180 ± 0.0009, M_W = 80.3692 ± 0.0133 GeV (PDG 2024 without CDF II, `data/pdg-2024/values.md`). Running to M_Pl = 1.22e19 GeV.

## Gates and reading fixed in advance

- **M-G0 (instrument)**: at the reference inputs (M_t 173.34, M_h 125.15, α_s 0.1184, M_W 80.384) λ(M_Pl) is within 0.0010 of -0.0143, and the critical top mass at M_h 125.15, α_s 0.1184 is within 0.3 GeV of the eq. 61 solution (171.17 GeV). If not, nothing is read.
- **Statistic**: M_crit at M_h 125.20, α_s 0.1180, M_W 80.3692. Its matching uncertainty x_m is the quadrature sum of the shifts from λ(M_t) ± 0.00030 and y_t(M_t) ± 0.00050. The input uncertainty x_in is the quadrature sum of the shifts from α_s ± 0.0009, M_h ± 0.11, M_W ± 0.0133. Prediction for the watch list: **M_t(pole) = M_crit ± sqrt(x_m² + x_in² + 0.3²)**.
- **M-G1 (reading)**: the new M_crit differs from 170.81 by more than 0.3 GeV → the tree-level scaling of iterations 134 to 145 was biased by more than the assumed error, and the T values of iteration 140 are recomputed here with the new budget (same three definitions, σ = sqrt(σ_exp² + σ_sch² + x_m² + x_in² + 0.3²)). Otherwise the earlier numbers stand and only the error is stated anew. In both cases the registered reading of iteration 140 is applied unchanged: T < 2 for at least one definition → lead 43 alive; 2 ≤ T ≤ 5 for all → strained; T > 5 for all → rejected at M_Pl.

## Limits known before

Not blind (the answer is near 171 GeV, known from eq. 61). The fits are linear around the reference point; the measured point is 0.8 GeV away in M_t, well inside their range. Higher-order terms of the running (four loops) are not included; Buttazzo et al. estimate them below the matching error. One analyst.
