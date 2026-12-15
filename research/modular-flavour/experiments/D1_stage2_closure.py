"""D1 stage 2 — CLOSURE TEST with extra freedom for the 24 census models with n_nu=3 (A4 18, S4 6; P_net_complex = 6 >= 5 observables, so NOT predictive).
FROZEN SPEC (before running). Question: can any of these families reach chi2 <= 1 (5 NuFIT observables, same data/chi2/charged-lepton solver as D1_stage1_fit.py) with FREE complex neutrino couplings c2/c1, c3/c1 and tau (6 real parameters)?
Method: per model, 30 random starts (tau uniform in fundamental domain; |c|~logU(0.03,30), phases U(0,2pi)), Nelder-Mead 350 iterations on (Re tau, Im tau, Re c2, Im c2, Re c3, Im c3); objective = min over charged-lepton root branches and both orderings of chi2.
Interpretation: min chi2 <= 1 => family is 'fittable but NON-predictive' (P>=N_obs; consistent with the earlier meta-pattern). min chi2 > 9 (3 sigma, 1 dof excess) after 30 starts => 'closed even with extra freedom' (search-limited: reported with the number of starts, NOT a proof). 1<chi2<=9: inconclusive.
No pass/fail claim about predictivity is made here; this stage does not produce survivors. Control: for one model, mock data from the model's own random parameters must be recovered (chi2<1e-3 from some start) — instrument check.
"""
import sys, os, json, time
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import D1_stage1_fit as D
import census_modular as C
NSTART, NIT = 30, 350
_models = None
def models():
    global _models
    if _models is None: _models = [m for m in C.build_models() if m["n_nu"] == 3 and m["P_net_complex"] == 6]
    return _models
def make(m, th):
    c = np.array([1.0, th[2]+1j*th[3], th[4]+1j*th[5]], complex)
    mm = dict(m); mm["M_nu"] = lambda taus, _c, _o=m["M_nu"]: _o(taus, c); return mm
def chi_of(m, th, tgt_by_order=None):
    tau = np.array([th[0]+1j*np.clip(th[1], 0.5, 3.5)]); pen = 100.0*max(0, 0.5-th[1])**2+100.0*max(0, th[1]-3.5)**2
    try: res, nr = D.obs_all(make(m, th), tau)
    except Exception: return 1e6
    best = 1e6
    for order in (0, 1):
        ob = res[order]["obs"][0]            # (NB,5)
        if tgt_by_order is None: ch = D.chi2_of(ob, order)
        else: ch = D.chi2_of(ob, order, tgt_by_order[order][0], tgt_by_order[order][1])
        ch = np.where(np.isfinite(ch), ch, 1e6); best = min(best, float(ch.min()))
    return best+pen
def start(rng):
    x = rng.uniform(-.5, .5); y = np.sqrt(1-x**2)+rng.uniform(0, 1.5)
    out = [x, y]
    for _ in range(2):
        mag = np.exp(rng.uniform(np.log(.03), np.log(30))); ph = rng.uniform(0, 2*np.pi); out += [mag*np.cos(ph), mag*np.sin(ph)]
    return np.array(out)
def task(mi):
    m = models()[mi]; rng = np.random.default_rng(500+mi); best = (1e9, None); t0 = time.time()
    for s in range(NSTART):
        th0 = start(rng); r = minimize(lambda t: chi_of(m, t), th0, method="Nelder-Mead", options=dict(maxiter=NIT, xatol=1e-6, fatol=1e-6))
        if r.fun < best[0]: best = (float(r.fun), r.x.tolist())
    return {"id": m["id"], "group": m["group"], "chi2_min": best[0], "theta": best[1], "seconds": time.time()-t0}
def control():
    m = models()[0]; rng = np.random.default_rng(9); th = start(rng); th[1] = 1.4
    tau = np.array([th[0]+1j*th[1]]); res, _ = D.obs_all(make(m, th), tau)
    ob = res[0]["obs"][0]; k = int(np.nanargmin(np.where(np.isfinite(ob).all(1), 0, 1)))
    tgt = ob[k]; sig = np.array([D.DATA[0][q][1] for q in D.KEYS]); tg = {0: (tgt, sig), 1: (tgt, sig)}
    r = min((minimize(lambda t: chi_of(m, t, tg), np.concatenate([th[:2]+rng.normal(0, .05, 2), th[2:]*(1+rng.normal(0, .05, 4))]), method="Nelder-Mead", options=dict(maxiter=500)).fun for _ in range(5)))
    return float(r)
if __name__ == "__main__":
    t0 = time.time(); n = len(models()); print("models", n, flush=True)
    with Pool(14) as p: out = p.map(task, range(n), chunksize=1)
    ctrl = control()
    out_j = {"spec": __doc__, "results": out, "control_mock_recovery_chi2": ctrl, "runtime_s": time.time()-t0,
             "n_fittable_chi2_le_1": sum(r["chi2_min"] <= 1 for r in out), "n_closed_chi2_gt_9": sum(r["chi2_min"] > 9 for r in out), "n_inconclusive": sum(1 < r["chi2_min"] <= 9 for r in out)}
    json.dump(out_j, open("results/D1_stage2.json", "w"), indent=1)
    for r in sorted(out, key=lambda r: r["chi2_min"]): print(f"{r['chi2_min']:12.4f}  {r['id']}")
    print("control mock chi2", ctrl, "| fittable", out_j["n_fittable_chi2_le_1"], "closed", out_j["n_closed_chi2_gt_9"], "inconclusive", out_j["n_inconclusive"], "| %.0fs" % out_j["runtime_s"])
