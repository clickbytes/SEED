"""K2.2b — response to adversarial review item 1/2: AS-Higgs criticality with free transition scale k_tr AND an alpha_s nuisance.
FROZEN SPEC (before running): model = {lambda=beta_lambda=0 at k_tr} gives predicted (Mt*, Mh*)(k_tr, alpha_s(MZ)) via the same 3-loop machinery (R08F2) with R08F's linearised matching evaluated at the trial alpha_s
(init(Mt, Mh, a3=alpha_s)). Parameters: log10 k_tr and alpha_s. Data: Mh=125.15±0.24; alpha_s=0.1180±0.0009 (PDG-like, from memory); Mt scenarios (pole-mass-like uncertainties; scheme/MC-vs-pole systematic declared 0.7 GeV in S3):
 S1 Mt=173.34±0.82 (R08F), S2 Mt=172.57±hypot(.29,.3), S3 Mt=172.57±hypot(.29,.3,.7). chi2 = ((Mt*-Mt)/sMt)^2 + ((Mh*-Mh)/.24)^2 + ((as-0.1180)/.0009)^2; 3 data, 2 parameters -> 1 dof.
Criterion (calibrated, replaces the earlier box rule): viable iff chi2_min <= 9 (1 dof, 3 sigma). Report chi2_min, best k_tr, alpha_s per scenario.
"""
import sys, json
import numpy as np
from scipy.optimize import fsolve, minimize
sys.path.insert(0, "experiments")
import R08F_foundation_higgs_criticality as R1
import R08F2_foundation_3loop as F
_init0 = R1.init
def solve(lk, a3, guess):
    R1.init = lambda Mt, Mh, a3_=a3, **kw: _init0(Mt, Mh, a3=a3_)
    try:
        def f(p):
            x, b, _ = F.at(p[0], p[1], 10**lk, 3); return [x[6], b]
        r, info, ier, msg = fsolve(f, guess, full_output=True, xtol=1e-11); return r, ier == 1
    finally: R1.init = _init0
SC = {"S1": (173.34, np.hypot(.76, .3)), "S2": (172.57, np.hypot(.29, .3)), "S3": (172.57, np.hypot(np.hypot(.29, .3), .7))}
out = {}
for name, (mt, st) in SC.items():
    state = {"g": (171.1, 125.2)}
    def chi(v):
        lk, a3 = v
        if not (16.0 < lk < 19.2): return 1e6
        r, ok = solve(lk, a3, state["g"])
        if not ok: return 1e6
        state["g"] = tuple(r); return ((r[0]-mt)/st)**2+((r[1]-125.15)/.24)**2+((a3-0.1180)/.0009)**2
    best = min((minimize(chi, x0, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=120)) for x0 in ([17.65, 0.1180], [17.4, 0.1170], [17.9, 0.1190])), key=lambda r: r.fun)
    out[name] = dict(Mt=mt, sMt=float(st), chi2_min=float(best.fun), log10_k=float(best.x[0]), alpha_s=float(best.x[1]), viable=bool(best.fun <= 9)); print(name, out[name], flush=True)
json.dump(out, open("results/K22b_as_higgs_nuisance.json", "w"), indent=1)
