"""R08F — FOUNDATION branch (B08): does Higgs criticality lambda(M_Pl)=0 AND beta_lambda(M_Pl)=0 agree with measured (Mt, Mh)?

FROZEN SPEC (before running)
Hypothesis (optional, inherited): lambda_H(M_Pl)=0 and beta_lambda(M_Pl)=0. Two conditions, two inputs (Mt, Mh) -> solvable; the TEST is
  whether the solution (Mt*, Mh*) agrees with measurements Mt=173.34±0.82 GeV (0.76 (+) 0.3 in quadrature), Mh=125.15±0.24 GeV.
Inputs/equations: SM RGEs one+two loop from sources/sm_rge.md (Buttazzo et al 1307.3536 App. B, eqs 96-99,101), matching at mu=Mt eqs 55,57-60,
  alpha3(MZ)=0.1184 fixed. Declared approximations: yb=ytau=0 (not source-loaded); 3-loop and 4-loop terms omitted (NOT transcribed);
  M_Pl=1.2e19 GeV (paper), alternative reduced Planck mass 2.435e18 GeV as sensitivity.
Step 0 (instrument check, must PASS before step 1): integrate Mt->M_Pl at central inputs; compare with paper eqs 61a-e:
  g1 .6154, g2 .5055, g3 .4873, yt .3825, lambda -.0143. Tolerances (frozen): couplings within 1.5% relative; lambda within 0.003 absolute
  (budget for omitted 3-loop + yb,ytau). Also qualitative: lambda crosses 0 at ~1e10 GeV (paper: ~1e10; accept 1e9.5..1e11), beta_lambda zero at 1e17-1e18.
Step 1: solve lambda(M_Pl)=0, beta_lambda(M_Pl)=0 for (Mt,Mh) via fsolve. Report distance in sigma from measurement.
Pass for FOUNDATION (as a physical candidate): both |Mt*-173.34|<3 sigma_Mt-equivalent AND |Mh*-125.15|<3 sigma_Mh with error budget enlarged by the
  instrument-check shifts (Step 2). Fail otherwise.
Step 2 (robustness): shift lambda(M_Pl) by ±0.003 (omitted-loop budget) and recompute (Mt*,Mh*); repeat for reduced Planck mass.
Controls: (i) 1-loop only vs 2-loop (size of loop effect); (ii) RK4 hand integrator vs solve_ivp agreement 1e-8.
Search budget: none (root finding). Multiplicity: 1 hypothesis.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve

K = 1/(16*np.pi**2)


def rhs(L, x, loops=2):
    G1, G2, G3, Yt, lam = x
    k1, k2 = K, K*K
    d = np.zeros(5)
    d[0] = G1**2*(k1*4.1 + (k2*(44*G3/5 + 27*G2/10 + 199*G1/50 - 17*Yt/10) if loops > 1 else 0))
    d[1] = G2**2*(k1*(-19/6) + (k2*(12*G3 + 35*G2/6 + 9*G1/10 - 3*Yt/2) if loops > 1 else 0))
    d[2] = G3**2*(k1*(-7) + (k2*(-26*G3 + 9*G2/2 + 11*G1/10 - 2*Yt) if loops > 1 else 0))
    d[3] = Yt*(k1*(9*Yt/2 - 8*G3 - 9*G2/4 - 17*G1/20) + (k2*(Yt*(-12*Yt - 12*lam + 36*G3 + 225*G2/16 + 393*G1/80)
              + 6*lam**2 - 108*G3**2 - 23*G2**2/4 + 1187*G1**2/600 + 9*G3*G2 + 19*G3*G1/15 - 9*G2*G1/20) if loops > 1 else 0))
    d[4] = k1*(lam*(12*lam + 6*Yt - 9*G2/2 - 9*G1/10) - 3*Yt**2 + 9*G2**2/16 + 27*G1**2/400 + 9*G2*G1/40)
    if loops > 1:
        d[4] += k2*(lam**2*(-156*lam - 72*Yt + 54*G2 + 54*G1/5) + lam*Yt*(-3*Yt/2 + 40*G3 + 45*G2/4 + 17*G1/4)
                    + lam*(-73*G2**2/16 + 1887*G1**2/400 + 117*G2*G1/40) + Yt**2*(15*Yt - 16*G3 - 4*G1/5)
                    + Yt*(-9*G2**2/8 - 171*G1**2/200 + 63*G2*G1/20) + 305*G2**3/32 - 3411*G1**3/4000 - 289*G2**2*G1/160 - 1677*G2*G1**2/800)
    return d      # d/d ln(mu^2)


def init(Mt, Mh, a3=0.1184, MW=80.384):
    lam = 0.12604 + 0.00206*(Mh - 125.15) - 0.00004*(Mt - 173.34)
    yt = 0.93690 + 0.00556*(Mt - 173.34) - 0.00042*(a3 - 0.1184)/0.0007
    g2 = 0.64779 + 0.00004*(Mt - 173.34) + 0.00011*(MW - 80.384)/0.014
    gY = 0.35830 + 0.00011*(Mt - 173.34) - 0.00020*(MW - 80.384)/0.014
    g3 = 1.1666 + 0.00314*(a3 - 0.1184)/0.0007 - 0.00046*(Mt - 173.34)
    return np.array([5/3*gY**2, g2**2, g3**2, yt**2, lam])


def run(Mt, Mh, mu_end, loops=2, rtol=1e-12):
    x0 = init(Mt, Mh)
    s = solve_ivp(lambda L, x: rhs(L, x, loops), [np.log(Mt**2), np.log(mu_end**2)], x0, rtol=rtol, atol=1e-14, method="DOP853", dense_output=True)
    return s


def beta_lam(x, loops=2):          # d lambda / d ln mu
    return 2*rhs(0, x, loops)[4]


def at_Pl(Mt, Mh, MPl, loops=2):
    s = run(Mt, Mh, MPl, loops); x = s.y[:, -1]
    return x, s


def rk4(Mt, Mh, mu_end, n=20000, loops=2):
    x = init(Mt, Mh); L0, L1 = np.log(Mt**2), np.log(mu_end**2); h = (L1 - L0)/n; L = L0
    f = lambda L, x: rhs(L, x, loops)
    for _ in range(n):
        k1 = f(L, x); k2 = f(L + h/2, x + h/2*k1); k3 = f(L + h/2, x + h/2*k2); k4 = f(L + h, x + h*k3)
        x = x + h/6*(k1 + 2*k2 + 2*k3 + k4); L += h
    return x


if __name__ == "__main__":
    MPl = 1.2e19; out = {"frozen_spec": __doc__}
    Mt0, Mh0 = 173.34, 125.15
    x, s = at_Pl(Mt0, Mh0, MPl)
    paper = {"g1": 0.6154, "g2": 0.5055, "g3": 0.4873, "yt": 0.3825, "lambda": -0.0143}
    mine = {"g1": float(np.sqrt(x[0])), "g2": float(np.sqrt(x[1])), "g3": float(np.sqrt(x[2])), "yt": float(np.sqrt(x[3])), "lambda": float(x[4])}
    chk = {k: {"paper": paper[k], "this": mine[k], "rel_or_abs_err": (abs(mine[k]-paper[k])/paper[k] if k != "lambda" else abs(mine[k]-paper[k]))} for k in paper}
    out["step0_central"] = chk
    # scale where lambda crosses zero, where beta_lambda crosses zero
    Ls = np.linspace(np.log(Mt0**2), np.log(MPl**2), 20000); Xs = s.sol(Ls)
    lam = Xs[4]; bl = np.array([beta_lam(Xs[:, i]) for i in range(Xs.shape[1])])
    mu = np.exp(Ls/2)
    i0 = np.where(np.diff(np.sign(lam)) != 0)[0]; ib = np.where(np.diff(np.sign(bl)) != 0)[0]
    out["lambda_zero_scale_GeV"] = [float(mu[i]) for i in i0]; out["beta_lambda_zero_scale_GeV"] = [float(mu[i]) for i in ib]
    out["beta_lambda_at_MPl_central"] = float(bl[-1])
    xr = rk4(Mt0, Mh0, MPl)
    out["rk4_vs_dop853_max_abs"] = float(np.abs(xr - x).max())
    x1, _ = at_Pl(Mt0, Mh0, MPl, loops=1); out["one_loop_lambda_MPl"] = float(x1[4]); out["two_loop_lambda_MPl"] = float(x[4])
    ok0 = all(chk[k]["rel_or_abs_err"] < (0.003 if k == "lambda" else 0.015) for k in chk) and (10**9.5 <= (out["lambda_zero_scale_GeV"] or [0])[0] <= 10**11) \
        and bool(ib.size and 1e17 <= mu[ib[0]] <= 1e18)
    out["step0_pass"] = bool(ok0)
    if ok0:
        def F(p, MP=MPl, shift=0.0):
            xx, _ = at_Pl(p[0], p[1], MP); return [xx[4] - shift, beta_lam(xx)]
        sol = {}
        for name, MP, sh in (("MPl", MPl, 0.0), ("MPl_lam+0.003", MPl, 0.003), ("MPl_lam-0.003", MPl, -0.003), ("reduced_MPl", 2.435e18, 0.0)):
            r, info, ier, msg = fsolve(lambda p: F(p, MP, sh), [171.0, 125.0], full_output=True, xtol=1e-12)
            sol[name] = {"Mt_star": float(r[0]), "Mh_star": float(r[1]), "converged": ier == 1,
                         "dMt_sigma": float((r[0]-173.34)/np.hypot(0.76, 0.3)), "dMh_sigma": float((r[1]-125.15)/0.24)}
        out["step1_2_solutions"] = sol
        s0 = sol["MPl"]
        out["foundation_pass"] = bool(abs(s0["dMt_sigma"]) < 3 and abs(s0["dMh_sigma"]) < 3)
    json.dump(out, open("results/R08F_foundation.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "frozen_spec"}, indent=1))
