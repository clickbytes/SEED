"""R05b — Retrospective alpha3 'prediction' from 1-loop MSSM-like running (positive-control extension of R05a).

FROZEN SPEC (before running)
Hypothesis: with MSSM-like content (b=(33/5,1,-3)) above M_S=1 TeV, requiring alpha1=alpha2 at M_G determines alpha_G and M_G; the implied alpha3(M_S) then agrees with the SM-3-loop-evolved measured value within 3 input-sigma
  (alpha3(MZ)=0.1184±0.0007 -> ~0.6% in alpha3, propagated). This is ONE retrospective prediction (3 couplings - 2 free parameters M_G, alpha_G), NOT blind (alpha3 known).
Inputs: SM 3-loop running M_t->M_S from R05a machinery (declared: mixed-order matching: SM 3-loop below, MSSM 1-loop above; no threshold corrections at M_S or M_G; yb,ytau tree estimates).
New inputs introduced vs SM-only: field content (MSSM spectrum), M_S (scanned 0.5..10 TeV for sensitivity; 1 TeV is the frozen value). Count them in accounting.
Pass: |alpha3_pred(M_S)/alpha3_meas(M_S) - 1| < 3 sigma_input (=1.8%) at M_S=1 TeV. Fail: otherwise. Also report the same at 2-loop-like theory error scale: typical threshold corrections are O(1-3%) in alpha3 (NOT modelled -> declared limitation).
Budget: analytic. Control: with SM slopes (b=(41/10,-19/6,-7)) the same procedure must fail (large discrepancy), reproducing R05a's failure.
"""
import json, sys
import numpy as np
sys.path.insert(0, "experiments")
import R05a_gauge_unification as G
s3 = G.trajectory(loops=3)
def run(MS, b):
    x = s3.sol(np.log(MS**2)); ai = 4*np.pi/np.array([x[0], x[1], x[2]])          # alpha_i^-1 at M_S (g1 GUT-normalised)
    # alpha1=alpha2 at t: ai1 - b1 t/(2pi) = ai2 - b2 t/(2pi), t=ln(M_G/M_S)
    t = 2*np.pi*(ai[0]-ai[1])/(b[0]-b[1]); aG = ai[0] - b[0]*t/(2*np.pi)
    a3_pred_inv = aG + b[2]*t/(2*np.pi)                                              # alpha3^-1(M_S) predicted
    return {"M_S": MS, "M_G_GeV": float(MS*np.exp(t)), "alpha_G_inv": float(aG), "alpha3_inv_pred": float(a3_pred_inv), "alpha3_inv_meas": float(ai[2]),
            "rel_diff_alpha3": float(ai[2]/a3_pred_inv - 1)}
out = {"frozen_spec": __doc__, "MSSM": [run(ms, np.array([33/5, 1.0, -3.0])) for ms in (500., 1000., 3000., 10000.)],
       "SM_control": run(1000., np.array([41/10, -19/6, -7.0]))}
sig = 0.0007/0.1184
m1 = [r for r in out["MSSM"] if r["M_S"] == 1000.][0]
out["sigma_input_rel"] = sig; out["pass"] = bool(abs(m1["rel_diff_alpha3"]) < 3*sig); out["control_fails"] = bool(abs(out["SM_control"]["rel_diff_alpha3"]) > 0.1)
json.dump(out, open("results/R05b_mssm_alpha3.json", "w"), indent=1)
for r in out["MSSM"]: print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
print("SM control:", {k: round(v, 4) for k, v in out["SM_control"].items()}); print("pass", out["pass"], "control_fails", out["control_fails"], "sigma_in", round(sig, 4))
