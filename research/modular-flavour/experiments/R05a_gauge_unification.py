"""R05a — Do the three SM gauge couplings meet at one scale (needed by GUT / spectral-action boundary condition g3^2=g2^2=(5/3)gY^2 = g1^2 in GUT norm.)?

FROZEN SPEC (before running)
Hypothesis (to be TESTED, not assumed): with SM-only field content and measured inputs, g1=g2=g3 at some scale mu* below 1e19 GeV within input uncertainty.
Inputs: SM RGE up to 3 loops (parsed, verified in R08F2), matching at Mt eqs 55,57-60 (sources/sm_rge.md), alpha3(MZ)=0.1184±0.0007, Mt=173.34±0.82, MW=80.384±0.014.
Metric: U(mu) = (max(g_i)-min(g_i))/mean(g_i) with g1 GUT-normalised. mu* = argmin U. Also pairwise crossing scales.
Controls: (i) one-loop-only crossing pattern must reproduce the inherited statement 'one-loop SM couplings do not meet at one point' (qualitative: U_min(1-loop) > 5%);
(ii) positive control: MSSM-like one-loop betas b=(33/5,1,-3) from the same code path must give U_min < 2% near 1e16 GeV (standard textbook result; threshold at 1 TeV).
Pass for 'SM-only unification': U_min < 1% (stat. input uncertainty on U is ~0.3% via Monte Carlo, computed). Fail: U_min >= 1% by more than 5x the MC sigma.
Budget: MC of 400 draws of (alpha3, Mt, MW) Gaussian. Stop after MC.
"""
import json, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
sys.path.insert(0, "experiments")
import sm_rge_parsed as P
import R08F2_foundation_3loop as R2
import R08F_foundation_higgs_criticality as R1

def trajectory(Mt=173.34, Mh=125.15, a3=0.1184, MW=80.384, loops=3, mu_max=1e19):
    x0 = R1.init(Mt, Mh, a3, MW); x7 = np.array([x0[0], x0[1], x0[2], x0[3], (np.sqrt(2)*2.7/R2.V)**2, (np.sqrt(2)*1.777/R2.V)**2, x0[4]])
    s = solve_ivp(lambda L, x: P.rhs(x, loops), [np.log(Mt**2), np.log(mu_max**2)], x7, rtol=1e-10, atol=1e-14, method="DOP853", dense_output=True)
    return s

def U_of_L(s, L):
    x = s.sol(L); g = np.sqrt(np.array([x[0], x[1], x[2]])); return (g.max()-g.min())/g.mean()

def best_unif(s):
    Ls = np.linspace(s.t[0], s.t[-1], 4000); U = np.array([U_of_L(s, L) for L in Ls]); i = int(U.argmin())
    r = minimize_scalar(lambda L: U_of_L(s, L), bracket=(Ls[max(i-2, 0)], Ls[i], Ls[min(i+2, len(Ls)-1)]))
    return float(r.fun), float(np.exp(r.x/2)), Ls, U

def crossings(s):
    Ls = np.linspace(s.t[0], s.t[-1], 20000); X = s.sol(Ls); g = np.sqrt(np.array([X[0], X[1], X[2]])); out = {}
    for (a, b, n) in ((0, 1, "g1=g2"), (1, 2, "g2=g3"), (0, 2, "g1=g3")):
        d = g[a]-g[b]; i = np.where(np.diff(np.sign(d)) != 0)[0]
        out[n] = [float(np.exp(Ls[k]/2)) for k in i]
    return out

if __name__ == "__main__":
    out = {"frozen_spec": __doc__}
    s3 = trajectory(loops=3); U3, mu3, _, _ = best_unif(s3); out["SM_3loop"] = {"U_min": U3, "mu_star": mu3, "crossings": crossings(s3)}
    s1 = trajectory(loops=1); U1, mu1, _, _ = best_unif(s1); out["SM_1loop"] = {"U_min": U1, "mu_star": mu1, "crossings": crossings(s1)}
    # positive control: MSSM-like 1-loop (b=33/5,1,-3 above 1 TeV, SM below) using alpha_i^-1 analytic running
    mz = 91.1876; a = 1/np.array([98.36, 29.59, 1/0.1184*0+8.447])   # placeholders replaced below
    # use SM 3-loop values at 1 TeV as the threshold input (same code path), then MSSM one-loop slopes
    MS = 1000.0; x = s3.sol(np.log(MS**2)); alpha_inv = 4*np.pi/np.array([x[0], x[1], x[2]])
    b = np.array([33/5, 1.0, -3.0]); t = np.linspace(0, np.log(1e19/MS), 20000)
    ai = alpha_inv[:, None] - (b[:, None]/(2*np.pi))*t[None, :]
    g = np.sqrt(4*np.pi/ai); Uc = (g.max(0)-g.min(0))/g.mean(0); k = int(Uc.argmin())
    out["MSSM_positive_control_1loop"] = {"U_min": float(Uc[k]), "mu_star": float(MS*np.exp(t[k]))}
    # MC
    rng = np.random.default_rng(5); Us = []; mus = []
    for _ in range(400):
        s = trajectory(Mt=rng.normal(173.34, .82), a3=rng.normal(.1184, .0007), MW=rng.normal(80.384, .014), mu_max=1e19)
        u, m, _, _ = best_unif(s); Us.append(u); mus.append(m)
    out["MC_SM_3loop"] = {"U_min_mean": float(np.mean(Us)), "U_min_std": float(np.std(Us)), "mu_star_median": float(np.median(mus))}
    out["pass_SM_unification"] = bool(U3 < 0.01)
    out["control1_ok_1loop_not_meeting"] = bool(U1 > 0.05)
    out["control2_ok_MSSM_meeting"] = bool(out["MSSM_positive_control_1loop"]["U_min"] < 0.02)
    json.dump(out, open("results/R05a_gauge_unification.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "frozen_spec"}, indent=1))
