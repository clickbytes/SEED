"""R03c-challenge: Sum m_nu distribution of S4 Model II in the neutrino sector alone (spectrum depends only on tau,u,v).
FROZEN SPEC (before running): sample 2.4e6 points from the R03c sampler (sample_params), keep points with NORMAL ordering column assignment (R03c COLS['NO']) and
r=(m2^2-m1^2)/|m3^2-m1^2| (R03c's definition) within 3 sigma of 0.0298 (sigma 2.7% rel: 0.0298±0.0024*... uses NuFIT ratio 7.49e-5/2.513e-3), scale to dm31^2=2.513e-3 (R03c's DM31).
Report fractions with Sum < 0.064 (DESI-LCDM), 0.12 (Planck+BAO), 0.16 (DESI-w0wa), and the minimum. Prediction: Sum in [0.059,0.12] for essentially all points (agent finding);
tension with DESI-LCDM = fraction below 0.064 is small (<20%) — falsified if >=50% below 0.064.  Only a neutrino-sector statement (no angle fits): an upper bound on viable fraction.
"""
import sys, json
import numpy as np
sys.path.insert(0, "experiments")
import R03c_s4_models as R, modular_s4 as S
rng = np.random.default_rng(77)
r0 = 7.49e-5/2.513e-3; sr = r0*np.hypot(0.19/7.49, 0.020/2.513)
chunk = 200_000; tot = 0; keep = []
for _ in range(12):
    tau, u, v = R.sample_params(chunk, "II", rng)
    Y = np.array(S.Y_forms(tau))
    M = R.Mnu_II(Y, u, v); M = M/np.maximum(np.abs(M).max((1, 2)), 1e-300)[:, None, None]
    m, V = R.takagi(M)
    cols = R.COLS[0]; n = np.arange(chunk)
    mo = m[n[:, None], cols]
    with np.errstate(all="ignore"):
        r = (mo[:, 1]**2-mo[:, 0]**2)/np.abs(mo[:, 2]**2-mo[:, 0]**2)
        scale = np.sqrt(R.DM31/np.abs(mo[:, 2]**2-mo[:, 0]**2)); S_ = scale*mo.sum(1)
        ok = np.isfinite(r) & np.isfinite(S_) & (np.abs(r-r0) < 3*sr) & (mo[:, 2] > mo[:, 1])
    keep.append(S_[ok]); tot += chunk
K = np.concatenate(keep)
out = {"N_samples": tot, "n_NO_r_ok": int(K.size), "min_sum": float(K.min()) if K.size else None,
       "frac_lt_0.064": float((K < 0.064).mean()) if K.size else None, "frac_lt_0.12": float((K < 0.12).mean()) if K.size else None,
       "frac_lt_0.16": float((K < 0.16).mean()) if K.size else None, "percentiles_1_10_50_90": [float(np.percentile(K, q)) for q in (1, 10, 50, 90)] if K.size else None}
out["prediction_holds"] = bool(K.size and out["frac_lt_0.064"] < 0.5)
json.dump(out, open("results/R03c_challenge_sum_mnu.json", "w"), indent=1); print(json.dumps(out, indent=1))
