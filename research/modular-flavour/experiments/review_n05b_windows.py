"""Review recomputation (archived for FIXLIST item 11): N05b null as a function of the null-window width.
Reads results/N05b_common_factor.json (cov_log), draws 400000 log-uniform deviations in [-ln f, ln f]^3 for f in (1.5, 3, 10, 30), removes the GLS common factor,
and reports P(null chi2 <= 11.83) (gate pass rate) and P(null chi2 <= 3.656) (p value of the observed chi2). Seed 1. No criterion is changed by this script.
"""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
C = np.array(json.load(open(os.path.join(HERE, "..", "results", "N05b_common_factor.json")))["cov_log"]); Ci = np.linalg.inv(C); one = np.ones(3); w = Ci@one/(one@Ci@one); rng = np.random.default_rng(1)
out = {}
for fac in (1.5, 3, 10, 30):
    Ls = rng.uniform(-np.log(fac), np.log(fac), (400000, 3)); rs = Ls-(Ls@w)[:, None]; nul = np.einsum('ni,ij,nj->n', rs, Ci, rs)
    out[str(fac)] = dict(pass_rate_le_11_83=float(np.mean(nul <= 11.83)), p_le_obs_3_656=float(np.mean(nul <= 3.656)))
json.dump(out, open(os.path.join(HERE, "..", "results", "review_n05b_windows.json"), "w"), indent=1); print(out)
