"""Information accounting for R03b (A4 see-saw, 4 params fit 4 observables). ORDER-OF-MAGNITUDE ESTIMATE; declared approximations:
 widths of the 4 parameter directions := 1/s_i with s_i the singular values of the whitened Jacobian saved in results/R03b_seesaw.json (jacobian_NO.singular_values);
 parameter ranges per direction: R in {0.2, 2, 20} (x0.1/x10 sensitivity), structure menus {group 10, weights+rep assignment 50, 12 discrete (perm x ordering), 6 charged-lepton roots} scaled x0.1/1/10.
 Baseline: observables {r, s12^2, s13^2, s23^2} free at resolution sigma: log2(range/sigma), ranges r:0.1, angles:1.
 Candidate predicts NOTHING among the 4 (fitted exactly, residual ~0): gain = L_baseline - (L_params + L_struct).
"""
import json, numpy as np
o = json.load(open("results/R03b_seesaw.json")); s = np.array(o["jacobian_NO"]["singular_values"])
sig = np.array([0.0298*np.hypot(0.19/7.49, 0.02/2.513), 0.0115, 0.00057, 0.015]); rng_obs = np.array([0.1, 1, 1, 1])
Lb = float(np.log2(rng_obs/sig).sum())
res = {"L_baseline_bits": Lb, "widths": (1/s).tolist(), "table": []}
for R in (0.2, 2.0, 20.0):
    Lp = float(np.maximum(0, np.log2(R*s)).sum())
    for m in (0.1, 1.0, 10.0):
        Ls = float(np.log2(10*m) + np.log2(50*m) + np.log2(12*m) + np.log2(6*m))
        res["table"].append({"param_range": R, "menu_scale": m, "L_params": Lp, "L_struct": Ls, "gain_bits": Lb - Lp - Ls})
g = [t["gain_bits"] for t in res["table"]]; res["gain_min_max"] = [min(g), max(g)]; res["gain_all_negative"] = bool(max(g) < 0)
json.dump(res, open("results/R03b_accounting.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "table"}, indent=1))
