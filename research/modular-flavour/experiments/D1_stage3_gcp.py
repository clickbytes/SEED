"""D1 stage 3 — FIRST PREDICTIVE TEST of the 24 census models with n_nu=3 under generalised CP (couplings in the real gCP subspace from gcp_basis.py; P = 2 (tau) + 2 (real ratios) = 4 < 5 observables).
FROZEN SPEC (before running; written 2026-12-15):
 Data/chi2/charged-lepton solver/orderings: identical to D1_stage1_fit.py (NuFIT 6.0, 5 observables, NO and IO). Pipeline validated end-to-end on published W2 (V01, 1e-4).
 Couplings: c = V t, t = (1, t2, t3) real (V: real basis of the gCP-fixed subspace; overall scale/phase irrelevant). Note: the parametrisation misses only the measure-zero slice t1=0; to cover it each start picks the
 normalised coordinate at random among the 3 (documented). Fit: 40 random starts/model, Nelder-Mead (Re tau, Im tau, t_a, t_b), 400 iterations; objective = min over charged-lepton branches and orderings.
 PASS (survivor): chi2_min <= 9.0 (= chi2.isf(0.0027, dof=1)). For survivors report Sum m_nu, m_bb, delta, Majorana phases at the best point; secondary frozen filter: Sum m_nu <= 0.120 eV (Planck+BAO) and flag Sum <= 0.064 eV (DESI-LCDM).
 Controls: (P) POSITIVE: published W2 couplings (real in the paper basis) must lie in the gCP-fixed subspace of its census model (|c - A conj c| / |c| < 1e-8 after the best global phase), and the fit for W2's census model must reach chi2 <= chi2 at the paper's point.
           (N) LOOK-ELSEWHERE: 10 random targets (as D1 stage 1 ranges), 6 starts per model per target; report the fraction of targets for which ANY model has chi2<=9 (calibrates how often P=4 families fit arbitrary data).
 No criterion changes after seeing results.
"""
import sys, os, json, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import D1_stage1_fit as D, census_modular as C, gcp_basis as G
CHI = 9.0
_M = None
def models():
    global _M
    if _M is None:
        _M = []
        for m in C.build_models():
            if m["n_nu"] == 3 and m["P_net_complex"] == 6:
                V, X, res, inv, d = G.gcp_real_basis(m); m = dict(m); m.update(V=V, X=X, gcp_res=res, gcp_inv=inv, gcp_dim=d); _M.append(m)
    return _M
def wrap(m, c):
    mm = dict(m); mm["M_nu"] = lambda taus, _c, _o=m["M_nu"]: _o(taus, c); return mm
def coeff(m, th, ax):
    t = np.ones(3); others = [i for i in range(3) if i != ax]; t[others[0]] = th[2]; t[others[1]] = th[3]; return m["V"]@t
def evaluate(m, th, ax, tg=None):
    tau = np.array([th[0]+1j*np.clip(th[1], 0.5, 3.5)]); pen = 100*max(0, .5-th[1])**2+100*max(0, th[1]-3.5)**2
    try: res, _ = D.obs_all(wrap(m, coeff(m, th, ax)), tau)
    except Exception: return 1e6, None
    best = (1e6, None)
    for order in (0, 1):
        ob = res[order]["obs"][0]
        ch = D.chi2_of(ob, order) if tg is None else D.chi2_of(ob, order, tg[0], tg[1]); ch = np.where(np.isfinite(ch), ch, 1e6)
        b = int(np.argmin(ch))
        if ch[b] < best[0]:
            best = (float(ch[b]), dict(order=order, obs=dict(zip(D.KEYS, map(float, ob[b]))), sum=float(res[order]["sum"][0, b]), mbb=float(res[order]["mbb"][0, b]),
                                      a21=float(res[order]["a21"][0, b]), a31=float(res[order]["a31"][0, b])))
    return best[0]+pen, best[1]
def start(rng):
    x = rng.uniform(-.5, .5); y = np.sqrt(1-x**2)+rng.uniform(0, 1.5)
    return np.array([x, y, *(rng.choice([-1, 1], 2)*np.exp(rng.uniform(np.log(.03), np.log(30), 2)))]), int(rng.integers(3))
def fit(m, nstart, nit, seed, tg=None):
    rng = np.random.default_rng(seed); best = (1e9, None, None, None)
    for _ in range(nstart):
        th0, ax = start(rng)
        r = minimize(lambda t: evaluate(m, t, ax, tg)[0], th0, method="Nelder-Mead", options=dict(maxiter=nit, xatol=1e-7, fatol=1e-7))
        if r.fun < best[0]: best = (float(r.fun), r.x.tolist(), ax, evaluate(m, r.x, ax, tg)[1])
    return best
def task_main(i):
    m = models()[i]; t0 = time.time(); b = fit(m, 40, 400, 900+i)
    return dict(id=m["id"], group=m["group"], gcp_res=m["gcp_res"], gcp_inv=m["gcp_inv"], gcp_dim=m["gcp_dim"], chi2_min=b[0], theta=b[1], axis=b[2], best=b[3], seconds=time.time()-t0)
def task_neg(args):
    i, tgs = args; m = models()[i]; sig = np.array([D.DATA[0][q][1] for q in D.KEYS]); out = []
    for j, t in enumerate(tgs): out.append(fit(m, 6, 300, 5000+31*i+j, ({0: None, 1: None} and (t, sig)))[0])
    return i, out
def control_positive():
    m = [x for x in models() if x["id"] == "A4_L3_k2_E[1:0,1':0,1'':0]"][0]
    import V01_benchmark_W2 as V                                             # re-runs V01 (prints) and gives Mpaper
    ts = np.random.default_rng(2).uniform(-.4, .4, 6)+1j*np.random.default_rng(3).uniform(1, 2, 6); I = np.eye(3)
    Bs = np.stack([m["M_nu"](ts, I[k]) for k in range(3)], -1).reshape(-1, 3)
    c, *_ = np.linalg.lstsq(Bs, V.Mpaper(ts, V.g).reshape(-1), rcond=None)
    Pr = m["V"]@np.linalg.lstsq(m["V"], c, rcond=None)[0]                     # complex projection onto span_C V (= whole space) is trivial; test REAL span:
    Vr = np.vstack([m["V"].real, m["V"].imag]); best = 1e9
    for ph in np.linspace(0, 2*np.pi, 721):
        cc = np.exp(1j*ph)*c; y = np.concatenate([cc.real, cc.imag]); t, *_ = np.linalg.lstsq(Vr, y, rcond=None); best = min(best, float(np.linalg.norm(Vr@t-y)/np.linalg.norm(y)))
    tau0 = 0.06026+1.01109j
    res, _ = D.obs_all(wrap(m, c), np.array([tau0])); ch_paper = float(np.nanmin(np.where(np.isfinite(D.chi2_of(res[0]["obs"][0], 0)), D.chi2_of(res[0]["obs"][0], 0), 1e6)))
    return dict(real_span_residual=best, chi2_at_paper_point_NuFIT6=ch_paper)
if __name__ == "__main__":
    T0 = time.time(); ms = models(); print("models", len(ms), "gCP residuals max %.1e" % max(m["gcp_res"] for m in ms), "dims", sorted({m["gcp_dim"] for m in ms}), flush=True)
    pc = control_positive(); print("positive control", pc, flush=True)
    with Pool(14) as p:
        main = p.map(task_main, range(len(ms)), chunksize=1); print("main done %.0fs" % (time.time()-T0), flush=True)
        rng = np.random.default_rng(77); N = 10
        tgs = np.stack([rng.uniform(0.01, 0.05, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.01, 0.06, N), rng.uniform(0, 360, N)], 1)
        neg = p.map(task_neg, [(i, tgs) for i in range(len(ms))], chunksize=1)
    mins = np.array([o for _, o in sorted(neg)]); frac = float((mins.min(0) <= CHI).mean())
    surv = [r for r in main if r["chi2_min"] <= CHI]
    w2 = [r for r in main if r["id"] == "A4_L3_k2_E[1:0,1':0,1'':0]"][0]
    out = dict(spec=__doc__, control_positive=pc, W2_model_fit_chi2=w2["chi2_min"], positive_pass=bool(pc["real_span_residual"] < 1e-8 and w2["chi2_min"] <= pc["chi2_at_paper_point_NuFIT6"]+1e-6),
               control_negative=dict(n_targets=N, frac_any_model_le_9=frac, per_target_best=mins.min(0).tolist()), results=main,
               survivors=[dict(id=r["id"], chi2=r["chi2_min"], **(r["best"] or {})) for r in surv],
               survivors_cosmo_ok=[r["id"] for r in surv if r["best"] and r["best"]["sum"] <= 0.120], runtime_s=time.time()-T0)
    json.dump(out, open(os.path.join(HERE, "..", "results", os.environ.get("D1S3_OUT", "D1_stage3_gcp.json")), "w"), indent=1, default=float)
    for r in sorted(main, key=lambda r: r["chi2_min"]):
        b = r["best"] or {}; print(f"{r['chi2_min']:10.3f} {r['id']:32s} ord={b.get('order')} sum={b.get('sum', float('nan')):.4f} mbb={b.get('mbb', float('nan')):.4f} delta={b.get('obs', {}).get('delta', float('nan')):.1f}")
    print("positive", out["positive_pass"], pc, "W2 fit", w2["chi2_min"], "| neg frac", frac, "| survivors", len(surv), "cosmo-ok", out["survivors_cosmo_ok"], "| %.0fs" % out["runtime_s"])
