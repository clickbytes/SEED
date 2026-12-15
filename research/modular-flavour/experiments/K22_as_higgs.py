"""K2.2 — Asymptotic-safety Higgs criticality with a FREE transition scale k_tr (Shaposhnikov-Wetterich logic, arXiv:0912.0208 eqs. 16-18: lambda(k_tr)~0 and beta_lambda(k_tr)~0, k_tr = M_P/sqrt(2 xi0) free).
FROZEN SPEC (before running): 3-loop (+4-loop QCD) SM RGEs from sources (R08F2 machinery, same inputs incl. disclosed yb/ytau estimates). For k_tr on a log grid 1e12..1.2e19 GeV solve lambda(k_tr)=0 & beta_lambda(k_tr)=0 for (Mt, Mh) (fsolve, same guesses continuation).
Measured: Mt=173.34±0.82 (R08F value; theory/scheme +-0.3 added in quadrature as in R08F2: hypot(.76,.3)), Mh=125.15±0.24. One free parameter (k_tr), two predictions => 1 degree of freedom.
PASS: exists k_tr with |dMt|<3 sigma AND |dMh|<3 sigma. Also report min over k_tr of chi2 = dMt^2+dMh^2 (sigma units) and where it occurs; plus SW's own linear formula eq.(12) (m_min = 126.3 + (mt-171.2)/2.1*4.1 - (as-0.1176)/0.002*1.5) at mt=172.57, as=0.1180 (PDG 2024 values from memory: mt 172.57±0.29? NOT verified) vs 125.15.
Control: at k_tr = 1.2e19 the result must reproduce R08F2 (Mt*=174.41, Mh*=132.13) within 1e-3 (instrument check).
"""
import sys, json
import numpy as np
from scipy.optimize import fsolve
sys.path.insert(0, "experiments")
import R08F2_foundation_3loop as F
sig_t, sig_h = np.hypot(.76, .3), .24
def solve(k, guess):
    def f(p):
        x, b, _ = F.at(p[0], p[1], k, 3); return [x[6], b]
    r, info, ier, msg = fsolve(f, guess, full_output=True, xtol=1e-12); return r, ier == 1
rows = []; guess = (174.4, 132.1)
for lk in np.arange(19.08, 11.9, -0.25):
    k = 10**lk; r, ok = solve(k, guess)
    if ok: guess = tuple(r)
    rows.append({"k_tr": k, "Mt": float(r[0]), "Mh": float(r[1]), "ok": bool(ok), "dMt_sig": float((r[0]-173.34)/sig_t), "dMh_sig": float((r[1]-125.15)/sig_h)}); print(f"{k:9.2e} ok={ok} Mt={r[0]:8.3f} Mh={r[1]:8.3f} dMt={rows[-1]['dMt_sig']:6.2f} dMh={rows[-1]['dMh_sig']:7.2f}", flush=True)
good = [r for r in rows if r["ok"]]; best = min(good, key=lambda r: r["dMt_sig"]**2+r["dMh_sig"]**2)
ctrl = [r for r in rows if abs(np.log10(r["k_tr"])-19.08) < 1e-6][0]
mmin = 126.3+(172.57-171.2)/2.1*4.1-(0.1180-0.1176)/0.002*1.5
out = {"rows": rows, "best": best, "pass": bool(any(abs(r["dMt_sig"]) < 3 and abs(r["dMh_sig"]) < 3 for r in good)),
       "control_matches_R08F2": bool(abs(ctrl["Mt"]-174.414) < 1e-3 and abs(ctrl["Mh"]-132.134) < 1e-3), "SW_eq12_modern_inputs_GeV": mmin, "SW_eq12_dev_from_125.15_theory_sigma_2.2": (mmin-125.15)/2.2}
json.dump(out, open("results/K22_as_higgs.json", "w"), indent=1); print({k: v for k, v in out.items() if k != "rows"})
