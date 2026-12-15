"""Apply accounting.py to R03a (A4 Weinberg, tau only) on CALIBRATION observables only {r, s12^2, s13^2} (staged rule: validation/reserved untouched).
Frozen declarations: ranges r in [1e-3,1] log-range ln(1e3)=6.9 -> use log-ratio range with sigma relative; s12^2,s13^2 in [0,1]; tau ranges: Re 1, Im 2.1 (fund. domain box);
menus: group choice 10, weight/rep assignment menu 50, row permutation 6 (sensitivity: x0.1 and x10 each).
"""
import json, sys, itertools
import numpy as np
sys.path.insert(0, "experiments")
import R03a_weinberg_tau as R, accounting as A
o = json.load(open("results/R03a_weinberg_tau.json"))
tau = complex(*o["best"]["tau"]); perm = tuple(o["best"]["perm"])
sig = np.array([R.D["r"][1], R.D["s12"][1], R.D["s13"][1]]); mu = np.array([R.D["r"][0], R.D["s12"][0], R.D["s13"][0]])
def pred(t):
    Y = R.M._Ys(np.array([t])); ob = R.obs_from_Y(*Y, perm)
    return np.array([float(ob["r"][0]), float(ob["s12sq"][0]), float(ob["s13sq"][0])])
p0 = pred(tau); h = 1e-6
J = np.stack([(pred(tau + h) - pred(tau - h))/(2*h), (pred(tau + 1j*h) - pred(tau - 1j*h))/(2*h)], 1)
z = (p0 - mu)/sig
rng_obs = np.array([np.log(1e3)*mu[0]*0 + 1.0, 1.0, 1.0])     # r treated on linear [0,1] scale at its sigma: declared
res = {}
for sm in (0.1, 1, 10):
    menus = [10*sm, 50*sm, 6*sm]
    # no observable is used to fit (params fixed by best chi2 but they ARE calibrated on these same observables): n_fitted_obs=3 would hide misfit,
    # so we report the honest 'predicted' accounting (n_fitted_obs=0): cost of coding the data given the best-fit model + cost of the parameters.
    res[f"menu_x{sm}"] = A.gain(rng_obs, sig, z, np.array([1.0, 2.1]), J, menus, n_fitted_obs=0)
res["z_scores"] = z.tolist(); res["pred"] = p0.tolist(); res["fisher_widths"] = A.fisher_widths(J, sig).tolist()
json.dump(res, open("results/R03a_accounting.json", "w"), indent=1)
print(json.dumps(res, indent=1))
