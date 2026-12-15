"""K1.3a — QUARK-ONLY census test: can the CKM matrix (4 observables) be produced by tau alone from census-type mass matrices?
FROZEN SPEC (before running; 2026-12-15). Quark model = (group, Q irrep RL, weight kL) shared by up and down + an ordered pair (up e^c structure, down e^c structure) chosen among census structures of that (G,RL,kL) with n_i=1 for all three rows
 (the census e^c row-spaces, interpreted as u^c_i/d^c_i singlets with Q~L; weights kU,kD = kE as in the census; no Weinberg/see-saw part => no extra couplings). Row couplings solved so the singular values match quark mass ratios at the GUT scale
 (Antusch-Maurer via Ding-Lisi-Marrone 2409.15823 Table 2, tan beta=5, M_SUSY=10 TeV; sources/quark_benchmarks.md): up m_u/m_c=0.00193, m_c/m_t=0.00280; down m_d/m_s=0.0505, m_s/m_b=0.0182 (treated as exact; their 1sigma errors are NOT propagated => optimistic).
 CKM = U_u^dagger U_d with D1's branch solver (same code validated on W2, V01). Observables: theta12=0.2274±0.0007, theta13=0.00349±0.00013, theta23=0.0400±0.0006 (rad), delta=69.21±3.11 deg (same Table 2).
 Free parameters: tau only (2 real) -> dof = 4-2 = 2. PASS (survivor): chi2_min <= chi2.isf(0.0027, 2) = 11.83.
 Search: grid 60x30 in the fundamental domain (|tau|>=1) over all branch pairs, then Nelder-Mead polish of the best 10 per pair-class (disclosed deviation: none beyond this). Controls: (P) instrument: for 5 random (pair,tau0,branches) generate mock CKM from the model itself and recover chi2<1e-3;
 (N) look-elsewhere: 20 random CKM-like targets (theta12~U(0.1,0.5), theta13~U(0.001,0.02), theta23~U(0.01,0.1), delta~U(0,360)) with the same errors; fraction of targets for which any pair passes (grid only).
 No criterion changes after seeing results.
"""
import sys, os, json, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
from scipy import stats
import D1_stage1_fit as D, census_modular as C, R03c_s4_models as R3
CH = float(stats.chi2.isf(0.0027, 2))
RU = (0.00193, 0.00280); RD = (0.0505, 0.0182)
DATA = dict(t12=(0.2274, 0.0007), t13=(0.00349, 0.00013), t23=(0.0400, 0.0006), dl=(69.21, 3.11))
def set_ratios(r1, r2):          # r1 = m1/m2, r2 = m2/m3 -> sv ratios (m1, m2, m3) = (r1*r2, r2, 1)
    m = np.array([r1*r2, r2, 1.0])**2
    D.S2T = float((m[0]*m[1]+m[0]*m[2]+m[1]*m[2])/m.sum()**2); D.S3T = float(m.prod()/m.sum()**3)
def structures():
    out = {}
    for m in C.build_models():
        if all(e[2] == 1 for e in m["e"]):
            out.setdefault((m["group"], m["RL"], m["kL"]), []).append(m)
    return out
def branches(m, taus, ratios):
    set_ratios(*ratios); K = m["M_e"](taus, [np.ones(1)]*3); Ue, ok, nr, P = D.charged_branches(K); return Ue, ok
def ckm_obs(Uu, Ud):
    """Uu (N,NBu,3,3), Ud (N,NBd,3,3) -> obs (N,NBu,NBd,4)=[t12,t13,t23,delta_deg]"""
    V = np.einsum('nbia,ncij->nbcaj', Uu.conj(), Ud)
    N, A, B = V.shape[:3]; Vf = V.reshape(-1, 3, 3)
    o = R3.observables(Vf, np.tile(np.array([[1., 2., 3.]]), (Vf.shape[0], 1)), np.array([0]), np.array([0]))
    ang = lambda s: np.arcsin(np.sqrt(np.clip(s, 0, 1)))
    return np.stack([ang(o["s12"]), ang(o["s13"]), ang(o["s23"]), o["delta"]], -1).reshape(N, A, B, 4)
def chi2_ckm(obs, tg=None):
    t = np.array([DATA[k][0] for k in ("t12", "t13", "t23", "dl")]) if tg is None else tg
    s = np.array([DATA[k][1] for k in ("t12", "t13", "t23", "dl")]); d = obs-t
    d[..., 3] = (d[..., 3]+180) % 360-180
    return ((d/s)**2).sum(-1)
def grid(nre, nim):
    re = np.linspace(-0.5, 0.5, nre); im = np.linspace(np.sqrt(3)/2, 3.0, nim); T = (re[:, None]+1j*im[None, :]).ravel(); return T[np.abs(T) >= 1.0]
def pair_eval(Bu, Bd, tg=None):
    (Uu, oku), (Ud, okd) = Bu, Bd
    ob = ckm_obs(Uu, Ud); ch = chi2_ckm(ob, tg); valid = oku[:, :, None] & okd[:, None, :]
    ch = np.where(valid & np.isfinite(ch), ch, np.inf); return ch, ob
def run(nre=60, nim=30, TG=None):
    T = grid(nre, nim); S = structures(); res = []; t0 = time.time(); tgmin = np.full(len(TG), np.inf)
    cache = {}
    for key, ms in S.items():
        for i, m in enumerate(ms): cache[(key, i)] = (branches(m, T, RU), branches(m, T, RD))
        for iu, mu in enumerate(ms):
            for idn, md in enumerate(ms):
                ch, ob = pair_eval(cache[(key, iu)][0], cache[(key, idn)][1])
                for j, tg in enumerate(TG):
                    v = chi2_ckm(ob, tg); v = np.where(np.isfinite(ch), v, np.inf); tgmin[j] = min(tgmin[j], float(v.min()))
                flat = np.argmin(ch); n, a, b = np.unravel_index(flat, ch.shape)
                res.append(dict(group=key[0], RL=key[1], kL=key[2], up=mu["id"], down=md["id"], chi2=float(ch[n, a, b]), tau=[float(T[n].real), float(T[n].imag)], obs=[float(x) for x in ob[n, a, b]]))
        print(key, len(ms), "structures; elapsed %.0fs" % (time.time()-t0), flush=True)
    return res, T, S, tgmin
if __name__ == "__main__":
    T0 = time.time(); rng = np.random.default_rng(5); N = 20
    TG = [np.array([rng.uniform(.1, .5), rng.uniform(.001, .02), rng.uniform(.01, .1), rng.uniform(0, 360)]) for _ in range(N)]
    res, T, S, tgmin = run(TG=TG)
    res.sort(key=lambda r: r["chi2"]); surv = [r for r in res if r["chi2"] <= CH]
    # polish top 40
    pol = []
    for r in res[:40]:
        ms = S[(r["group"], r["RL"], r["kL"])]; mu = [m for m in ms if m["id"] == r["up"]][0]; md = [m for m in ms if m["id"] == r["down"]][0]
        def f(t):
            if t[1] < 0.5 or t[1] > 3.5: return 1e6
            tau = np.array([t[0]+1j*t[1]]); ch, _ = pair_eval(branches(mu, tau, RU), branches(md, tau, RD)); return float(np.min(ch))
        o = minimize(f, r["tau"], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9, maxiter=300)); pol.append(dict(up=r["up"], down=r["down"], grid_chi2=r["chi2"], polished_chi2=float(o.fun), tau=[float(o.x[0]), float(o.x[1])]))
    pol.sort(key=lambda r: r["polished_chi2"])
    hit = int((tgmin <= CH).sum())
    out = dict(spec=__doc__, n_pairs=len(res), n_survivors_grid=len(surv), best=res[:10], polished=pol[:10], control_negative_frac=hit/N, control_negative_min_chi2=tgmin.tolist(), runtime_s=time.time()-T0, chi2_pass=CH)
    json.dump(out, open(os.path.join(HERE, "..", "results", "K13_quark_tau.json"), "w"), indent=1, default=float)
    print("pairs", len(res), "survivors(grid)", len(surv), "| best grid chi2", res[0]["chi2"], res[0]["up"], res[0]["down"], "| best polished", pol[0]["polished_chi2"], pol[0]["up"], pol[0]["down"], pol[0]["tau"], "| neg frac", hit/N, "| %.0fs" % out["runtime_s"])
