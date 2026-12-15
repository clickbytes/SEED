"""accounting.py — declared two-part description-length accounting (bits). NOT Kolmogorov complexity; a declared encoding only.

Grammar (declared, all choices explicit and varied in the sensitivity analysis):
  L_baseline(obs_i)  = log2(range_i / sigma_i)                         free-parameter encoding at experimental resolution sigma_i
  L_pred(obs_i)      = 0.5*log2(2*pi) + z_i^2 / (2 ln 2)               Gaussian code of the datum given a PREDICTED value (z = residual/sigma)
  L_param(p_j)       = log2(range_j / delta_j),  delta_j = 1/sqrt(F_jj) with F = J^T Sigma^-1 J (Fisher width, parameters needed for sigma-level fit)
  L_struct           = log2(menu size) per discrete structural choice (group, weights, rep assignment, perms)
  L_model            = L_struct + sum L_param + sum_i L_pred(obs_i predicted)
  gain               = sum_i L_baseline(obs_i)  -  L_model          (positive = compression under THIS encoding; not a proof of mechanism)
Observables used in a comparison must be the SAME for baseline and candidate (same precision, same data).
"""
import numpy as np

LN2 = np.log(2)


def L_baseline(rng, sigma):
    return np.log2(np.asarray(rng, float)/np.asarray(sigma, float))


def L_pred(z):
    return 0.5*np.log2(2*np.pi) + np.asarray(z, float)**2/(2*LN2)


def fisher_widths(J, sigma):
    """J: (n_obs, n_par) Jacobian of predicted observables wrt parameters; sigma: (n_obs,). Returns per-parameter widths 1/sqrt(F_jj)."""
    Jw = J/np.asarray(sigma)[:, None]
    F = Jw.T @ Jw
    return 1/np.sqrt(np.maximum(np.diag(F), 1e-300))


def L_param(prange, widths):
    # cost cannot be negative: if the Fisher width exceeds the prior range the parameter is unconstrained -> 0 bits (bug fixed 2026-12-14)
    return np.maximum(0.0, np.log2(np.asarray(prange, float)/np.asarray(widths, float)))


def gain(obs_ranges, sigmas, z, prange, J, struct_menus, n_fitted_obs=0):
    """obs_ranges/sigmas/z: arrays over the compared observables. The first n_fitted_obs observables are 'used to fit parameters':
    they are encoded as baseline-free (their information is in the parameters), the rest are predicted (cost L_pred).
    struct_menus: list of menu sizes of discrete choices."""
    Lb = L_baseline(obs_ranges, sigmas)
    fit = slice(0, n_fitted_obs); pred = slice(n_fitted_obs, None)
    Lp = L_param(prange, fisher_widths(J, sigmas[:J.shape[0]])) if J is not None else np.array([])
    Ls = float(np.sum(np.log2(struct_menus))) if len(struct_menus) else 0.0
    L_model = Ls + float(Lp.sum()) + float(L_pred(np.asarray(z)[pred]).sum()) + float(Lb[fit].sum()*0)  # fitted obs absorbed by params
    L_base = float(Lb.sum())
    return {"L_baseline": L_base, "L_struct": Ls, "L_params": float(Lp.sum()), "L_pred_obs": float(L_pred(np.asarray(z)[pred]).sum()),
            "L_model": L_model, "gain_bits": L_base - L_model}
