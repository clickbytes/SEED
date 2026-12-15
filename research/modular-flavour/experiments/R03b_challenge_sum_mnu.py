"""R03b-challenge: is the large Sum m_nu of the A4 see-saw (Example 3) structural?
FROZEN SPEC (written before running; it only ASKS about neutrino-mass spectrum, which depends only on (tau, g2/g1), not on the charged-lepton sector)
Question: over the full parameter space (tau in fundamental domain, g2/g1 complex with |g2/g1| log-uniform in [1e-3,1e3], random phase), among points with NORMAL
ordering and r = |dm21^2|/|m3^2-(m1^2+m2^2)/2| within 3 sigma (0.0298±3*2.7%) [model's own definition of r, see agent notes], what is the minimum of
Sum m_nu after scaling to the atmospheric splitting m3^2-(m1^2+m2^2)/2 = 2.4755e-3 eV^2 (=2.513e-3 - 7.49e-5/2)?
Prediction (hypothesis H): min Sum m_nu >= 0.12 eV for ALL such points (structural tension with Planck). Falsified (H false) if any sampled point gives Sum < 0.12 eV.
Samples: 4e6 (budget), seed fixed. Also record: smallest m_lightest. Stop after sampling. Limitations: random sampling cannot prove nonexistence.
"""
import sys, json
import numpy as np
sys.path.insert(0, "experiments")
import a4_lepton_model as M

rng = np.random.default_rng(2026)
N = 4_000_000; chunk = 250_000
best = {"sum": np.inf}; n_ok = 0; sums_ok = []; lights = []
r0 = 7.49e-5/2.513e-3; sr = r0*np.hypot(0.19/7.49, 0.020/2.513)
atm = 2.513e-3 - 7.49e-5/2
for c in range(N//chunk):
    re = rng.uniform(-0.5, 0.5, chunk); im = rng.uniform(0.866, 3.0, chunk); tau = re + 1j*im
    ok = np.abs(tau) >= 1; tau = tau[ok]; n = tau.size
    mag = 10**rng.uniform(-3, 3, n); ph = rng.uniform(0, 2*np.pi, n); g2 = mag*np.exp(1j*ph)
    mn, Un = M._takagi(M.M_nu(tau, 1.0, g2, 1.0))
    ms, Us, normal = M.label_masses(mn, Un)
    d21 = ms[:, 1]**2 - ms[:, 0]**2; a = np.abs(ms[:, 2]**2 - (ms[:, 0]**2 + ms[:, 1]**2)/2); r = d21/a
    sel = normal & np.isfinite(r) & (np.abs(r - r0) < 3*sr) & (a > 0)
    if sel.any():
        k = np.sqrt(atm/a[sel]); S = ms[sel].sum(1)*k; L = ms[sel, 0]*k
        n_ok += int(sel.sum()); sums_ok.append(S); lights.append(L)
        j = int(np.argmin(S))
        if S[j] < best["sum"]:
            best = {"sum": float(S[j]), "m_lightest": float(L[j]), "tau": [float(tau[sel][j].real), float(tau[sel][j].imag)], "g2": [float(g2[sel][j].real), float(g2[sel][j].imag)]}
S = np.concatenate(sums_ok) if sums_ok else np.array([]); L = np.concatenate(lights) if lights else np.array([])
out = {"frozen_spec": __doc__, "N_samples": N, "n_points_normal_and_r_within_3sigma": n_ok,
       "min_sum_mnu_eV": float(S.min()) if S.size else None, "percentiles_sum_1_5_50": [float(np.percentile(S, q)) for q in (1, 5, 50)] if S.size else None,
       "min_m_lightest_eV": float(L.min()) if L.size else None, "argmin": best,
       "fraction_below_0.12": float((S < 0.12).mean()) if S.size else None,
       "hypothesis_H_holds": bool(S.size > 0 and S.min() >= 0.12)}
json.dump(out, open("results/R03b_challenge_sum_mnu.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "frozen_spec"}, indent=1))
