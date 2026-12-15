"""R08F2 — FOUNDATION test redone with 3-loop RGEs (+4-loop QCD) and yb, ytau. Same hypothesis and pass criteria as R08F (frozen, UNCHANGED):
Step 0 instrument tolerances: couplings 1.5% relative, lambda 0.003 absolute vs paper eqs 61a-e; Step 1: solve lambda(M_Pl)=0 & beta_lambda(M_Pl)=0 for (Mt,Mh);
pass iff both within 3 sigma of (173.34±0.82, 125.15±0.24). NEW declared inputs: yb(Mt), ytau(Mt) NOT in source: estimated tree-level yb=sqrt2*2.7/246.22=0.0155,
ytau=sqrt2*1.777/246.22=0.0102 (running mass effects ignored); robustness: vary both by ±50%. Equations parsed from sources/sm_rge_3loop.md (no hand typing).
Additional pre-declared robustness (learned from R08F): sensitivity of (Mt*,Mh*) to a shift of beta_lambda by ±5e-5 (residual 4-loop+ uncertainty proxy).
"""
import json, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
sys.path.insert(0, "experiments")
import sm_rge_parsed as P
import R08F_foundation_higgs_criticality as R1

V = 246.21971
def init7(Mt, Mh, ybf=1.0):
    x = R1.init(Mt, Mh)
    yb2 = (np.sqrt(2)*2.7/V*ybf)**2; yta2 = (np.sqrt(2)*1.777/V*ybf)**2
    return np.array([x[0], x[1], x[2], x[3], yb2, yta2, x[4]])

def run(Mt, Mh, mu_end, loops=3, ybf=1.0):
    return solve_ivp(lambda L, x: P.rhs(x, loops), [np.log(Mt**2), np.log(mu_end**2)], init7(Mt, Mh, ybf), rtol=1e-11, atol=1e-14, method="DOP853", dense_output=True)

def at(Mt, Mh, MPl, loops=3, ybf=1.0):
    s = run(Mt, Mh, MPl, loops, ybf); x = s.y[:, -1]
    return x, 2*P.rhs(x, loops)[6], s

if __name__ == "__main__":
    MPl = 1.2e19; out = {"frozen_spec": __doc__}
    paper = {"g1": 0.6154, "g2": 0.5055, "g3": 0.4873, "yt": 0.3825, "lambda": -0.0143}
    res = {}
    for loops in (1, 2, 3):
        x, b, s = at(173.34, 125.15, MPl, loops)
        res[f"{loops}-loop"] = {"g1": float(np.sqrt(x[0])), "g2": float(np.sqrt(x[1])), "g3": float(np.sqrt(x[2])), "yt": float(np.sqrt(x[3])), "lambda": float(x[6]), "beta_lambda": float(b)}
    out["central_by_loop"] = res
    c = res["3-loop"]
    out["step0"] = {k: {"paper": paper[k], "this": c[k], "err": abs(c[k]-paper[k])/(paper[k] if k != "lambda" else 1)} for k in paper}
    out["step0_pass"] = all(v["err"] < (0.003 if k == "lambda" else 0.015) for k, v in out["step0"].items())
    # yb/ytau sensitivity
    out["lambda_MPl_vs_ybf"] = {str(f): float(at(173.34, 125.15, MPl, 3, f)[0][6]) for f in (0.5, 1.0, 1.5)}
    out["beta_MPl_vs_ybf"] = {str(f): float(at(173.34, 125.15, MPl, 3, f)[1]) for f in (0.5, 1.0, 1.5)}
    if out["step0_pass"]:
        def solve(MP=MPl, db=0.0, ybf=1.0, guess=(172.0, 127.0)):
            def F(p):
                x, b, _ = at(p[0], p[1], MP, 3, ybf); return [x[6], b - db]
            r, info, ier, msg = fsolve(F, guess, full_output=True, xtol=1e-12)
            return {"Mt_star": float(r[0]), "Mh_star": float(r[1]), "converged": ier == 1,
                    "dMt_sigma": float((r[0]-173.34)/np.hypot(.76, .3)), "dMh_sigma": float((r[1]-125.15)/.24)}
        sol = {"3loop_central": solve()}
        for db in (-5e-5, 5e-5): sol[f"dbeta={db:+.0e}"] = solve(db=db)
        for f in (0.5, 1.5): sol[f"yb_ytau_x{f}"] = solve(ybf=f)
        sol["reduced_MPl"] = solve(MP=2.435e18)
        out["solutions"] = sol
        s0 = sol["3loop_central"]; out["foundation_pass"] = bool(s0["converged"] and abs(s0["dMt_sigma"]) < 3 and abs(s0["dMh_sigma"]) < 3)
        # single condition lambda(MPl)=0 at Mh central
        from scipy.optimize import brentq
        Mt1 = brentq(lambda Mt: at(Mt, 125.15, MPl)[0][6], 165, 176)
        out["lambda_only_Mt_star"] = {"Mt": float(Mt1), "sigma": float((Mt1-173.34)/np.hypot(.76, .3)), "beta_there": float(at(Mt1, 125.15, MPl)[1])}
    json.dump(out, open("results/R08F2_foundation_3loop.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "frozen_spec"}, indent=1))
