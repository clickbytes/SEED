"""D1 stage 4 — FIRST PREDICTIVE see-saw test: the two A4 see-saw census models with P_gCP = 3 (A4_L3_k1_N3_k1, A4_L3_k2_N3_k0: tau + one real Dirac-coupling ratio; M_R one coupling) x every census charged-lepton structure with n_i=1 and the same kL (17 each) = 34 combinations. (Coordinator-verified: gCP property of M_nu with real couplings holds to 1e-14; covariance and a published see-saw (2012.13390 S2) validated by the agent, 7.6e-5.)
FROZEN SPEC (before running; 2026-12-15): parameters (Re tau, Im tau, phi) with Dirac real couplings (tD1,tD2) = (cos phi, sin phi) in the gCP real basis and Majorana coupling fixed (overall scale/sign irrelevant) => P=3 real parameters; observables = the same 5 NuFIT 6.0 ones, both orderings, same chi2/charged-lepton solver as D1 (pole ratios).
Search: 40 random starts per combination, Nelder-Mead 400 iterations, then polish of the best start (2000 iterations x 3 restarts). PASS (survivor): chi2_min <= chi2.isf(0.0027, dof=2) = 11.83 (nominal dof 5-3=2; the effective dof is smaller because of discrete branch/ordering/combination freedom: the NEGATIVE CONTROL is the calibration).
Controls: (P) 3 random combos: mock data from the model's own random parameters must be recovered to chi2<1e-3 by the same search; (N) look-elsewhere: 10 random targets (as stage 3 ranges), 6 starts x 300 iterations per combo: fraction of targets for which ANY combo passes. VERDICT RULE (frozen): survivors AND negative-control fraction <= 0.3 => 'predictive candidates' (then freeze predictions Sum m_nu, m_bb, delta, Majorana phases); negative-control fraction > 0.3 => 'fits, not evidence'; no survivors => 'closed'.
"""
import sys, os, json, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
from scipy import stats
from multiprocessing import Pool
import D1_stage1_fit as D, census_modular as C, census_seesaw as SS
CHI = float(stats.chi2.isf(0.0027, 2))
_cache = None
def combos():
    global _cache
    if _cache is None:
        ss = [m for m in SS.build_seesaw_models() if m["valid"] and m["P_gCP"] <= 4]
        cm = [m for m in C.build_models() if m["RL"] == "3" and m["group"] == "A4" and all(e[2] == 1 for e in m["e"])]
        _cache = []
        for s in ss:
            for c in cm:
                if c["kL"] == s["kL"]: _cache.append((s, c))
    return _cache
def evalp(i, th, tg=None):
    s, c = combos()[i]
    tau = np.array([th[0]+1j*np.clip(th[1], 0.5, 3.5)]); pen = 100*max(0, .5-th[1])**2+100*max(0, th[1]-3.5)**2
    cD = s["real_basis_D"]@np.array([np.cos(th[2]), np.sin(th[2])]); cM = s["real_basis_M"]@np.ones(s["n_M"])
    mm = dict(c); mm["M_nu"] = lambda taus, _c, _s=s: _s["M_nu"](taus, cD, cM)
    try: res, _ = D.obs_all(mm, tau)
    except Exception: return 1e6, None
    best = (1e6, None)
    for order in (0, 1):
        ob = res[order]["obs"][0]; ch = D.chi2_of(ob, order) if tg is None else D.chi2_of(ob, order, tg[0], tg[1]); ch = np.where(np.isfinite(ch), ch, 1e6); b = int(np.argmin(ch))
        if ch[b] < best[0]: best = (float(ch[b]), dict(order=order, obs=dict(zip(D.KEYS, map(float, ob[b]))), sum=float(res[order]["sum"][0, b]), mbb=float(res[order]["mbb"][0, b]), a21=float(res[order]["a21"][0, b]), a31=float(res[order]["a31"][0, b])))
    return best[0]+pen, best[1]
def start(rng):
    x = rng.uniform(-.5, .5); return np.array([x, np.sqrt(1-x**2)+rng.uniform(0, 1.5), rng.uniform(0, np.pi)])
def fit(i, nstart, nit, seed, tg=None, polish=False):
    rng = np.random.default_rng(seed); best = (1e9, None)
    for _ in range(nstart):
        r = minimize(lambda t: evalp(i, t, tg)[0], start(rng), method="Nelder-Mead", options=dict(maxiter=nit, xatol=1e-7, fatol=1e-7))
        if r.fun < best[0]: best = (float(r.fun), r.x.copy())
    if polish:
        cur = best[1]
        for rep in range(3):
            o = minimize(lambda t: evalp(i, t, tg)[0], cur, method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-9, fatol=1e-10))
            if o.fun < best[0]: best = (float(o.fun), o.x.copy())
            cur = o.x*(1+rng.normal(0, .02, 3))
    return best
def task_main(i):
    b = fit(i, 40, 400, 700+i, polish=True); s, c = combos()[i]; ev = evalp(i, b[1])
    return dict(seesaw=s["id"], charged=c["id"], chi2_min=b[0], theta=b[1].tolist(), best=ev[1])
def task_neg(args):
    i, tgs = args; sig = np.array([D.DATA[0][q][1] for q in D.KEYS])
    return i, [fit(i, 6, 300, 4000+17*i+j, (t, sig))[0] for j, t in enumerate(tgs)]
def task_pos(i):
    rng = np.random.default_rng(i+99); th = start(rng); th[1] = max(th[1], 1.1); ev = evalp(i, th)
    if ev[1] is None: return i, None
    tg = np.array([ev[1]["obs"][k] for k in D.KEYS]); sig = np.array([D.DATA[ev[1]["order"]][q][1] for q in D.KEYS])
    # need the target in ordering-agnostic form: both orderings use the same tg with their own data sigma; NO sigma used for both here
    return i, fit(i, 8, 400, 11+i, (tg, sig))[0]
if __name__ == "__main__":
    T0 = time.time(); n = len(combos()); print("combos", n, flush=True)
    with Pool(14) as p:
        main = p.map(task_main, range(n), chunksize=1); print("main done %.0fs" % (time.time()-T0), flush=True)
        pos = p.map(task_pos, [0, 17, 5, 22]); print("pos", pos, flush=True)
        rng = np.random.default_rng(78); N = 10
        tgs = np.stack([rng.uniform(0.01, 0.05, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.01, 0.06, N), rng.uniform(0, 360, N)], 1)
        neg = p.map(task_neg, [(i, tgs) for i in range(n)], chunksize=1)
    mins = np.array([o for _, o in sorted(neg)]); frac = float((mins.min(0) <= CHI).mean())
    surv = [r for r in main if r["chi2_min"] <= CHI]
    verdict = "closed (no survivors)" if not surv else ("fits, not evidence" if frac > 0.3 else "predictive candidates")
    json.dump(dict(spec=__doc__, results=main, survivors=[dict(r) for r in surv], control_positive=pos, control_negative=dict(n_targets=N, frac_any_combo_le_pass=frac, per_target_best=mins.min(0).tolist()), verdict=verdict, runtime_s=time.time()-T0), open(os.path.join(HERE, "..", "results", "D1_stage4_seesaw.json"), "w"), indent=1, default=float)
    for r in sorted(main, key=lambda r: r["chi2_min"])[:12]:
        b = r["best"] or {}; print(f"{r['chi2_min']:10.3f} {r['seesaw']} | {r['charged']} ord={b.get('order')} sum={b.get('sum', float('nan')):.4f} mbb={b.get('mbb', float('nan')):.4f} delta={b.get('obs', {}).get('delta', float('nan')):.1f}")
    print("survivors", len(surv), "| neg frac", frac, "| verdict", verdict, "| %.0fs" % (time.time()-T0))
