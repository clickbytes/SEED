"""R03a — Feruglio A4 pure-Weinberg model (Example 1), parameters = tau only. See experiments/R03_spec.md (Amendment 1) for the FROZEN spec.
Stage 1 only unless it passes. Data: sources/data_neutrino_leptons.json (NuFIT 6.0 IC24 NO). Run: .venv/bin/python experiments/R03a_weinberg_tau.py
"""
import itertools, json, sys, time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, "experiments")
import a4_lepton_model as M

# symmetrised data (declared in the amendment)
D = {"r": (7.49e-5/2.513e-3, None), "s12": (0.308, 0.0115), "s13": (0.02215, 0.00057), "s23": (0.470, 0.015), "delta": (212.0, 34.0)}
D["r"] = (D["r"][0], D["r"][0]*np.hypot(0.19/7.49, 0.020/2.513))
CAL = ("r", "s12", "s13")
PERMS = list(itertools.permutations(range(3)))


def obs_from_Y(Y1, Y2, Y3, perm):
    """Weinberg matrix from arbitrary Y triplet (same structure as M.MR_mat); charged leptons diagonal, as in observables_weinberg."""
    Mn = np.zeros(Y1.shape + (3, 3), complex)
    Mn[..., 0, :] = np.stack([2*Y1, -Y3, -Y2], -1)
    Mn[..., 1, :] = np.stack([-Y3, 2*Y2, -Y1], -1)
    Mn[..., 2, :] = np.stack([-Y2, -Y1, 2*Y3], -1)
    mn, Un = M._takagi(Mn)
    ms, Us, normal = M.label_masses(mn, Un)
    me = np.ones(Y1.shape + (3,)) * np.array([1e-3, 1e-1, 1.0])
    UL = np.broadcast_to(np.eye(3), Y1.shape + (3, 3))
    return M._assemble(me, UL, ms, Us, normal, list(perm))


def chi2_cal(o):
    c = ((o["r"] - D["r"][0])/D["r"][1])**2 + ((o["s12sq"] - D["s12"][0])/D["s12"][1])**2 + ((o["s13sq"] - D["s13"][0])/D["s13"][1])**2
    return np.where(o["normal"], c, np.inf)


def scan_tau(tau, perm):
    Y = M._Ys(tau)
    return chi2_cal(obs_from_Y(Y[0], Y[1], Y[2], perm))


if __name__ == "__main__":
    t0 = time.time()
    re = np.linspace(-0.5, 0.5, 301); im = np.linspace(0.866, 3.0, 241)
    R, I = np.meshgrid(re, im); tau = (R + 1j*I).ravel()
    tau = tau[np.abs(tau) >= 1.0]
    out = {"n_grid": int(tau.size), "per_perm": {}}
    best = (np.inf, None, None)
    cand = []
    for p in PERMS:
        c2 = scan_tau(tau, p)
        k = np.argsort(c2)[:20]
        out["per_perm"][str(p)] = {"min_chi2_grid": float(c2.min()), "tau_at_min": [float(tau[np.argmin(c2)].real), float(tau[np.argmin(c2)].imag)]}
        cand += [(c2[i], p, tau[i]) for i in k]
    # local polish
    polished = []
    for c, p, t in sorted(cand, key=lambda x: x[0])[:60]:
        f = lambda x: float(scan_tau(np.array([x[0] + 1j*x[1]]), p)[0])
        r_ = minimize(f, [t.real, t.imag], method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-12, "maxiter": 2000})
        polished.append((r_.fun, p, complex(r_.x[0], r_.x[1])))
    polished.sort(key=lambda x: x[0])
    c2min, pbest, tbest = polished[0]
    out["best"] = {"chi2_cal": float(c2min), "perm": list(pbest), "tau": [tbest.real, tbest.imag]}
    out["stage1_pass_threshold"] = 9.0
    out["stage1_pass"] = bool(c2min <= 9.0)
    ob = obs_from_Y(*M._Ys(np.array([tbest])), pbest)
    out["best_calibration_obs"] = {k: float(np.ravel(ob[kk])[0]) for k, kk in (("r", "r"), ("s12", "s12sq"), ("s13", "s13sq"))}
    out["best_normal_ordering"] = bool(np.ravel(ob["normal"])[0])
    # top distinct minima (basins) for transparency
    out["top5_minima"] = [{"chi2": float(c), "perm": list(p), "tau": [t.real, t.imag]} for c, p, t in polished[:5]]
    # matched-trial random control: random complex triplets, same number of evaluations x perms, same stage-1 statistic
    rng = np.random.default_rng(11)
    ctrl = []
    for draw in range(20):
        Y = rng.normal(size=(3, tau.size)) + 1j*rng.normal(size=(3, tau.size))
        ctrl.append(float(min(chi2_cal(obs_from_Y(Y[0], Y[1], Y[2], p)).min() for p in PERMS)))
    out["random_control_min_chi2_grid_equiv"] = {"values": ctrl, "median": float(np.median(ctrl)), "min": float(min(ctrl))}
    out["seconds"] = time.time() - t0
    if out["stage1_pass"]:
        out["note"] = "Stage 1 passed: validation/reserved evaluation to be run in a SEPARATE step (R03a_stage2)."
    else:
        out["note"] = "Stage 1 FAILED: validation and reserved observables deliberately NOT evaluated."
    json.dump(out, open("results/R03a_weinberg_tau.json", "w"), indent=1, default=float)
    print(json.dumps({k: v for k, v in out.items() if k != "per_perm"}, indent=1, default=float))
