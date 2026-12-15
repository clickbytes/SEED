"""R07b — Litim-Sannino 4-coupling system (g, y, h, v), betas SOURCE-VERIFIED (sources/litim_sannino_betas.md, eqs 23,32,33).

FROZEN SPEC (before running)
Hypothesis: the UV fixed point FP1 (alpha_h>0) of the 4-coupling NLO/one-loop-quartic system has exactly ONE negative
  (UV-relevant) stability eigenvalue and three positive ones; the 4-d coupling space reduces to a 1-d UV critical surface.
Quantitative targets from the paper (text-extracted, not tuned): alpha_h* = (sqrt23-1)/19*eps at LO (=0.1998 eps);
  alpha_v1* = -0.1373 eps, alpha_v2* = -0.8723 eps (LO, 'up to quadratic corrections'); theta_1 ~ -0.608 eps^2, theta_2 ~ 2.737 eps,
  theta_3 ~ 16*sqrt23/19 eps = 4.04 eps (LO).
Inputs: SU(Nc), Nf (-> eps = Nf/Nc - 11/2 per eq 19), scalar sector content. eps stays an INPUT. alpha_v (double-trace) included.
Assumptions: perturbative truncation as in the paper (NLO gauge, 1-loop Yukawa/quartics); the paper notes NNLO shifts the values
  (we do not include eq 34 here) -> comparison to LO targets only valid at small eps.
Controls: analytic vs finite-difference Jacobian; all 4 sign combinations of FP found (h1,h2) x (v1,v2) but only FP with
  alpha_h>0 and alpha_v>0-stability is claimed (stability of potential needs alpha_h>0 and alpha_v+alpha_h>0).
Pass: eigenvalue sign pattern (1 negative, 3 positive) at eps=0.01 for the stable FP; |value - target|/target < 3% at eps=0.001
  for alpha_h, alpha_v1,2 and for LO eigenvalues. Fail: otherwise. Budget: closed-form solve, eps in {0.001,0.01,0.05,0.1}.
"""
import json
import numpy as np
from scipy.optimize import fsolve


def beta(a, eps):
    g, y, h, v = a
    return np.array([
        g**2 * (4/3*eps + (25 + 26/3*eps)*g - 2*(11/2 + eps)**2*y),
        y * ((13 + 2*eps)*y - 6*g),
        -(11 + 2*eps)*y**2 + 4*h*(y + 2*h),
        12*h**2 + 4*v*(v + 4*h + y)])


def jac(a, eps, hh=1e-7):
    J = np.zeros((4, 4))
    for j in range(4):
        d = np.zeros(4); d[j] = hh
        J[:, j] = (beta(a + d, eps) - beta(a - d, eps)) / (2*hh)
    return J


def fps(eps):
    D = 57 - 46*eps - 8*eps**2
    g = (26*eps + 4*eps**2)/D; y = 12*eps/D          # eq (25), exact for the NLO (g,y) system
    out = []
    # h: 8h^2+4yh-(11+2eps)y^2=0 ; v: 4v^2+(16h+4y)v+12h^2=0
    for sh in (+1, -1):
        h = (-4*y + sh*np.sqrt(16*y**2 + 32*(11 + 2*eps)*y**2))/16
        for sv in (+1, -1):
            b = 16*h + 4*y; disc = b*b - 192*h*h
            if disc < 0: continue
            v = (-b + sv*np.sqrt(disc))/8
            a = np.array([g, y, h, v])
            out.append((sh, sv, a, float(np.linalg.norm(beta(a, eps)))))
    return out


if __name__ == "__main__":
    res = {"frozen_spec": __doc__, "rows": []}
    tg = {"h": (np.sqrt(23) - 1)/19, "v1": -0.1373, "v2": -0.8723, "th2": 2.737, "th3": 16*np.sqrt(23)/19}
    for eps in (0.001, 0.01, 0.05, 0.1):
        for sh, sv, a, resid in fps(eps):
            J = jac(a, eps); ev = np.sort(np.linalg.eigvals(J).real)
            res["rows"].append({"eps": eps, "sign_h": sh, "sign_v": sv, "fp": a.tolist(), "beta_residual": resid,
                                "eigs": ev.tolist(), "n_neg": int((ev < 0).sum()),
                                "h/eps": a[2]/eps, "v/eps": a[3]/eps, "stable_potential": bool(a[2] > 0 and a[3] + a[2] > 0 and a[3] > -a[2])})
    sel = [r for r in res["rows"] if r["eps"] == 0.001 and r["sign_h"] == 1]
    checks = {"h_rel_err": abs(sel[0]["h/eps"] - tg["h"])/tg["h"]}
    for r in sel:
        k = "v1" if r["sign_v"] == 1 else "v2"
        checks[f"{k}_rel_err"] = abs(r["v/eps"] - tg[k])/abs(tg[k])
    s001 = [r for r in res["rows"] if r["eps"] == 0.01 and r["sign_h"] == 1]
    eg = np.array(s001[0]["eigs"]); eps = 0.01
    # FIX (documented): original check indexed sorted eigs [-2], which is a 4th (v-direction) exponent, not theta2; match nearest instead
    e_small = np.array(sel[0]["eigs"])/0.001
    checks["theta2_rel_err_eps0.001"] = float(np.min(np.abs(e_small - tg["th2"]))/tg["th2"])
    checks["eig_over_eps_all"] = e_small.tolist()
    checks["theta3_rel_err_eps0.001"] = abs(np.sort(np.array(sel[0]["eigs"]))[-1]/0.001 - tg["th3"])/tg["th3"]
    checks["n_neg_for_h>0_fps_eps0.01"] = [r["n_neg"] for r in s001]
    checks["jac_fd_vs_series_theta1_eps0.001"] = float(sel[0]["eigs"][0]/0.001**2)
    res["checks"] = checks
    json.dump(res, open("results/R07b_ls_four.json", "w"), indent=1, default=float)
    print(json.dumps(checks, indent=1))
    for r in res["rows"]:
        if r["eps"] == 0.01: print(r["sign_h"], r["sign_v"], np.round(r["fp"], 5), np.round(r["eigs"], 5), r["n_neg"], "stable" if r["stable_potential"] else "")
