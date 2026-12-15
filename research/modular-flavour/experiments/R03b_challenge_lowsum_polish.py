"""R03b-challenge-2: do exact fits with small Sum m_nu exist? Take starts that already have NO ordering, correct r (3 sigma) and Sum m_nu < 0.12 eV (from the neutrino-only sector),
then polish with the agent's batched Levenberg-Marquardt (R03b_seesaw_fit.lm) on the FULL 4-observable chi2 (r,s12^2,s13^2,s23^2; same data & sigmas), all 6 permutations.
FROZEN: Pass for 'tension with cosmology is structural' = NO polished solution with chi2<4 and Sum<0.12 among N=2400 low-Sum starts (all perms). Fail (structural claim) = at least one such solution.
Limitation: finite sampling cannot prove nonexistence; we report counts.
"""
import sys, json, itertools
import numpy as np
sys.path.insert(0, "experiments")
import R03b_seesaw_fit as F
import a4_lepton_model as M

rng = np.random.default_rng(99)
r0 = 7.49e-5/2.513e-3; sr = r0*np.hypot(0.19/7.49, 0.020/2.513); atm = 2.513e-3 - 7.49e-5/2
starts = []
while len(starts) < 2400:
    tau = rng.uniform(-0.5, 0.5, 200000) + 1j*rng.uniform(0.866, 3.0, 200000); tau = tau[np.abs(tau) >= 1]
    g2 = 10**rng.uniform(-3, 3, tau.size)*np.exp(2j*np.pi*rng.uniform(0, 1, tau.size))
    mn, Un = M._takagi(M.M_nu(tau, 1.0, g2, 1.0)); ms, Us, normal = M.label_masses(mn, Un)
    a = np.abs(ms[:, 2]**2 - (ms[:, 0]**2 + ms[:, 1]**2)/2); r = (ms[:, 1]**2 - ms[:, 0]**2)/a
    S = ms.sum(1)*np.sqrt(atm/a)
    sel = normal & np.isfinite(r) & (np.abs(r - r0) < 3*sr) & (S < 0.12)
    starts += list(zip(tau[sel], g2[sel]))
starts = starts[:2400]
tau = np.array([s[0] for s in starts]); g2 = np.array([s[1] for s in starts])
x0 = np.stack([tau.real, tau.imag, g2.real, g2.imag], 1)
Y = M._Ys(tau); a, b, feas, _, _ = F.solve_ab(Y)
res = {"n_starts": len(starts), "n_feasible_ab": int(np.sum(feas)), "per_perm": {}}
found = []
for perm in itertools.permutations(range(3)):
    ab0 = np.stack([a, b], 1)
    ok = feas & np.isfinite(ab0).all(1)
    if not ok.any(): continue
    x, ab, cost = F.lm(x0[ok], ab0[ok], perm, "NO")
    good = cost < 4
    # recompute Sum m for the good ones
    S = []
    for xi, abi in zip(x[good], ab[good]):
        t = xi[0] + 1j*max(xi[1], 0.3); gg = xi[2] + 1j*xi[3]
        o, aa, bb, fe, c = F.full_point(t, gg, perm, "NO", ab=abi)
        m = np.asarray(o["m"]).ravel(); S.append(float(m.sum()*np.sqrt(atm/abs(m[2]**2 - (m[0]**2 + m[1]**2)/2))))
    res["per_perm"][str(perm)] = {"n_run": int(ok.sum()), "n_chi2_lt_4": int(good.sum()), "min_chi2": float(cost.min()), "sum_mnu_of_good": sorted(S)[:5]}
    found += S
res["n_good_total"] = len(found); res["good_with_sum_lt_0.12"] = int(sum(s < 0.12 for s in found))
res["min_sum_among_good"] = float(min(found)) if found else None
res["structural_claim_holds"] = bool(res["good_with_sum_lt_0.12"] == 0)
json.dump(res, open("results/R03b_challenge_lowsum_polish.json", "w"), indent=1)
print(json.dumps(res, indent=1))
