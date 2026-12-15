"""D1 stage-1 exhaustive tau-only fit of the 19 census models with P_net_complex==2. FROZEN spec (see task); run:
   .venv/bin/python experiments/D1_stage1_fit.py   -> results/D1_stage1.json
Charged-lepton row couplings are solved so that sv(M_e) ~ (me,mmu,mtau): with t_i=|w_i|^2, p_i=t_i|K_i|^2 (sum p=1):
   prod p * Q = S3T,  sum_{i<j} p_i p_j S_ij = S2T  (S_ij = 1-|<K_i,K_j>|^2/(|K_i|^2|K_j|^2), Q=|detK|^2/prod|K_i|^2).
Roots enumerated COMPLETELY by 1-D scan in s=p_b (b=0,1,2 charts; p_j,p_k from quadratic) + bisection; deduped.
Branch id = (argmax p, p_{b+1}>p_{b+2}) + 6*sub (sub = rank by p_max among roots with same label).
PMNS = U_e^dag U_nu, U_nu^T M_nu U_nu = diag (a4_lepton_model convention; census M_nu is a L-basis symmetric matrix, same as a4).
"""
import sys, os, json, time, itertools
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
from scipy.optimize import least_squares, minimize
from scipy import stats
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import census_modular as C
import R03c_s4_models as R3
import a4_lepton_model as A4L

# ---------------- frozen constants
ME, MMU, MTAU = 0.000511, 0.10566, 1.77686
_e = np.array([ME, MMU, MTAU])**2
S2T = (_e[0]*_e[1]+_e[0]*_e[2]+_e[1]*_e[2])/_e.sum()**2
S3T = _e.prod()/_e.sum()**3
CHI2_PASS = stats.chi2.isf(0.0027, 3)
_r0 = 7.49e-5/2.513e-3
DATA = {  # (value, sigma) ; NO identical to R03a/R03c D dict; IO from IC24 rows (symmetrised)
    0: {"r": (_r0, _r0*np.hypot(0.19/7.49, 0.020/2.513)), "s12": (0.308, 0.0115), "s13": (0.02215, 0.00057), "s23": (0.470, 0.015), "delta": (212.0, 34.0)},
}
_r1 = 7.49e-5/2.484e-3
DATA[1] = {"r": (_r1, _r1*np.hypot(0.19/7.49, 0.020/2.484)), "s12": (0.308, 0.0115), "s13": (0.02231, 0.00056), "s23": (0.550, 0.0135), "delta": (274.0, 23.5)}
KEYS = ["s13", "s12", "s23", "r", "delta"]
DM31 = {0: 2.513e-3, 1: 2.484e-3}
NS = 400
LOGS = np.linspace(np.log(1e-12), np.log(1-1e-9), NS)


# ---------------- charged-lepton weights
def _g(s, b, n2, S, Q, sg):
    """g(s)=log S2 - log S2T and p-vectors for chart b, sign sg. s (N,M)."""
    N = s.shape[0]; j = (b+1) % 3; k = (b+2) % 3
    P0 = (S3T/Q)[:, None]
    u = 1-s; v = P0/s
    disc = u*u-4*v
    sq = np.sqrt(np.where(disc >= 0, disc, np.nan))
    zb = (u+sq)/2; zs = v/zb
    pj = zb if sg == 0 else zs; pk = zs if sg == 0 else zb
    S2 = s*pj*S[:, b, j][:, None]+s*pk*S[:, b, k][:, None]+pj*pk*S[:, j, k][:, None]
    return np.log(S2)-np.log(S2T), pj, pk


def solve_p(K):
    """K (N,3,3) -> list over taus of (nroots,3) p arrays (sum=1) with sorting/dedupe."""
    N = K.shape[0]
    n2 = (np.abs(K)**2).sum(-1)
    G = np.einsum('nia,nja->nij', K, K.conj())
    with np.errstate(all='ignore'):
        S = 1-np.abs(G)**2/(n2[:, :, None]*n2[:, None, :])
        Q = np.abs(np.linalg.det(K))**2/np.prod(n2, 1)
        found = []   # (tau_idx, p (3,))
        s_grid = np.exp(LOGS)[None, :]*np.ones((N, 1))
        for b in range(3):
            j = (b+1) % 3; k = (b+2) % 3
            for sg in (0, 1):
                g, _, _ = _g(s_grid, b, n2, S, Q, sg)
                f0 = g[:, :-1]; f1 = g[:, 1:]
                br = np.isfinite(f0) & np.isfinite(f1) & (np.sign(f0) != np.sign(f1))
                ti, mi = np.nonzero(br)
                if len(ti) == 0: continue
                lo = LOGS[mi].copy(); hi = LOGS[mi+1].copy()
                flo = f0[ti, mi]
                n2s, Ss, Qs = n2[ti], S[ti], Q[ti]
                for _ in range(70):
                    mid = 0.5*(lo+hi)
                    gm, _, _ = _g(np.exp(mid)[:, None], b, n2s, Ss, Qs, sg)
                    gm = gm[:, 0]
                    okm = np.isfinite(gm)
                    same = np.sign(gm) == np.sign(flo)
                    # nan -> treat as 'outside' : shrink toward hi if nan
                    lo = np.where(okm & same, mid, lo); hi = np.where(okm & ~same, mid, hi)
                    hi = np.where(~okm, mid, hi)
                s = np.exp(0.5*(lo+hi))
                gm, pj, pk = _g(s[:, None], b, n2s, Ss, Qs, sg)
                good = np.isfinite(gm[:, 0]) & (np.abs(gm[:, 0]) < 1e-8)
                p = np.zeros((len(ti), 3)); p[:, b] = s; p[:, j] = pj[:, 0]; p[:, k] = pk[:, 0]
                good &= (p > 0).all(1) & np.isfinite(p).all(1)
                for t_, pp in zip(ti[good], p[good]): found.append((t_, pp))
    out = [[] for _ in range(N)]
    for t_, pp in found:
        lp = np.log(pp)
        if not any(np.abs(lp-np.log(q)).max() < 1e-5 for q in out[t_]): out[t_].append(pp)
    return out, n2


def label_of(p):
    b = int(np.argmax(p)); j = (b+1) % 3; k = (b+2) % 3
    return b*2+(0 if p[j] > p[k] else 1)


NSUB = 3
NB = 6*NSUB


def charged_branches(K):
    """returns Ue (N,NB,3,3), ok (N,NB), nroots (N,), p-sv residual not computed here."""
    roots, n2 = solve_p(K)
    N = K.shape[0]
    Ue = np.tile(np.eye(3, dtype=complex), (N, NB, 1, 1)); ok = np.zeros((N, NB), bool); nr = np.zeros(N, int)
    P = np.full((N, NB, 3), np.nan)
    Hs = []; idx = []
    for t_, rs in enumerate(roots):
        nr[t_] = len(rs)
        cnt = {}
        for p in sorted(rs, key=lambda q: -q.max()):
            lab = label_of(p); sub = cnt.get(lab, 0); cnt[lab] = sub+1
            if sub >= NSUB: continue
            Hs.append(np.einsum('i,ia,ib->ab', p/n2[t_], K[t_].conj(), K[t_])); idx.append((t_, lab+6*sub)); P[t_, lab+6*sub] = p
    if idx:
        H = np.array(Hs); H = (H+H.conj().transpose(0, 2, 1))/2
        ev, U = np.linalg.eigh(H)
        for (t_, bi), u in zip(idx, U):
            Ue[t_, bi] = u; ok[t_, bi] = True
    return Ue, ok, nr, P


# ---------------- neutrino side / observables
def takagi_a4(M):
    return A4L._takagi(M)


def obs_all(model, taus):
    """taus (N,) complex -> dict order-> (obs (N,NB,5) with nan for invalid, extra dict arrays), plus nroots."""
    taus = np.atleast_1d(np.asarray(taus, complex)); N = len(taus)
    K = model["M_e"](taus, [np.ones(1)]*3)       # (N,3,3) unit couplings
    Ue, ok, nr, P = charged_branches(K)
    Mn = model["M_nu"](taus, np.ones(1, complex))
    Mn = Mn/np.maximum(np.abs(Mn).max((1, 2)), 1e-300)[:, None, None]
    m, Unu = takagi_a4(Mn)
    U = np.einsum('nbia,nij->nbaj', Ue.conj(), Unu)       # Ue^dag Unu : (N,NB,3,3)  [Ue^dag]_{ai}=conj(Ue_ia)
    U = np.einsum('nbia,nij->nbaj', Ue.conj(), Unu)
    res = {'P': P}
    Uf = U.reshape(N*NB, 3, 3); mf = np.repeat(m, NB, axis=0)
    for order in (0, 1):
        o = R3.observables(Uf, mf, np.array([0]), np.array([order]))
        a = np.stack([o["s13"], o["s12"], o["s23"], o["r"], o["delta"]], -1).reshape(N, NB, 5)
        a = np.where(ok[:, :, None], a, np.nan)
        # m_bb, sum with proper dm31
        cols = R3.COLS[order]
        Uo = Uf[:, :, cols]; mo = mf[:, cols]
        sc = np.sqrt(DM31[order]/np.abs(mo[:, 2]**2-mo[:, 0]**2))
        mbb = np.abs((Uo[:, 0, :]**2*mo).sum(1))*sc
        res[order] = dict(obs=a, sum=(sc*mo.sum(1)).reshape(N, NB), mbb=mbb.reshape(N, NB),
                          a21=o["a21"].reshape(N, NB), a31=o["a31"].reshape(N, NB))
    return res, nr


def chi2_of(obs, order, tgt=None, sig=None):
    """obs (...,5) -> chi2 (...). tgt (5,) values (default NuFIT) sig (5,)."""
    D = DATA[order]
    t = np.array([D[k][0] for k in KEYS]) if tgt is None else tgt
    s = np.array([D[k][1] for k in KEYS]) if sig is None else sig
    d = obs-t
    d[..., 4] = (d[..., 4]+180) % 360-180
    return ((d/s)**2).sum(-1)


def sigmas(order):
    D = DATA[order]; return np.array([D[k][1] for k in KEYS])


def make_grid(nre, nim):
    re = np.linspace(-0.5, 0.5, nre); im = np.linspace(np.sqrt(3)/2, 3.0, nim)
    T = (re[:, None]+1j*im[None, :]).ravel()
    return T[np.abs(T) >= 1.0]


def warm_p(K1, pg):
    """single-tau Newton on s=p_b in the chart/sign of guess pg. returns p or None."""
    n2 = (np.abs(K1)**2).sum(-1)
    G = K1@K1.conj().T
    with np.errstate(all='ignore'):
        S = 1-np.abs(G)**2/(n2[:, None]*n2[None, :])
        Q = abs(np.linalg.det(K1))**2/n2.prod()
    b = int(np.argmax(pg)); j = (b+1) % 3; k = (b+2) % 3; sg = 0 if pg[j] > pg[k] else 1
    Sa, Qa, n2a = S[None], np.array([Q]), n2[None]
    def gf(x):
        g, _, _ = _g(np.array([[np.exp(x)]]), b, n2a, Sa, Qa, sg); return g[0, 0]
    x = np.log(pg[b]); h = 1e-7
    with np.errstate(all='ignore'):
        for _ in range(60):
            g0 = gf(x)
            if not np.isfinite(g0): return None
            if abs(g0) < 1e-12: break
            d = (gf(x+h)-g0)/h
            if not np.isfinite(d) or d == 0: return None
            x -= np.clip(g0/d, -0.3, 0.3)
        g0 = gf(x)
        if not (np.isfinite(g0) and abs(g0) < 1e-9): return None
        g, pj, pk = _g(np.array([[np.exp(x)]]), b, n2a, Sa, Qa, sg)
    p = np.zeros(3); p[b] = np.exp(x); p[j] = pj[0, 0]; p[k] = pk[0, 0]
    return p, n2


def warm_obs(model, tau, pg, order):
    K1 = model["M_e"](np.array([tau]), [np.ones(1)]*3)[0]
    r = warm_p(K1, pg)
    if r is None: return None
    p, n2 = r
    H = np.einsum('i,ia,ib->ab', p/n2, K1.conj(), K1); H = (H+H.conj().T)/2
    _, Ue = np.linalg.eigh(H)
    Mn = model["M_nu"](np.array([tau]), np.ones(1, complex)); Mn = Mn/max(np.abs(Mn).max(), 1e-300)
    m, Unu = takagi_a4(Mn)
    U = Ue.conj().T@Unu[0]
    o = R3.observables(U[None], m, np.array([0]), np.array([order]))
    return np.array([o["s13"][0], o["s12"][0], o["s23"][0], o["r"][0], o["delta"][0]]), p


def polish(model, tau0, bi, order, tgt, sig, pg):
    state = {"p": pg.copy()}
    def resid(x):
        o = warm_obs(model, x[0]+1j*x[1], state["p"], order)
        if o is None or not np.isfinite(o[0]).all(): return np.full(5, 1e3)
        state["p"] = o[1]
        d = o[0]-tgt; d[4] = (d[4]+180) % 360-180
        return d/sig
    x0 = np.array([tau0.real, tau0.imag])
    try:
        r = least_squares(resid, x0, bounds=([-0.5, np.sqrt(3)/2], [0.5, 3.0]), x_scale=[0.1, 0.1], diff_step=1e-6,
                          xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=60)
        f = float((r.fun**2).sum()); x = r.x
    except Exception:
        f, x = 1e9, x0
    return f, x



def fit_model(model, tgt, sig, order_set, nre, nim, npol, cache=None, pooled=False):
    """returns dict[(order)] -> best over branches (chi2,tau,bi). If pooled: polish best npol over all (branch,order) combined."""
    T = make_grid(nre, nim)
    if cache is None:
        cache = obs_all(model, T)
    res, nr = cache
    cand = []
    out = {}
    for order in order_set:
        c = chi2_of(res[order]["obs"], order, tgt[order], sig[order])      # (N,NB)
        c = np.where(np.isfinite(c), c, np.inf)
        out[order] = {}
        for bi in range(NB):
            col = c[:, bi]
            if not np.isfinite(col).any(): continue
            idx = np.argsort(col)[:(npol if not pooled else npol)]
            for i in idx:
                if np.isfinite(col[i]): cand.append((col[i], order, bi, i))
    if pooled:
        cand.sort(key=lambda x: x[0]); cand = cand[:npol]
    best = {}
    for (c0, order, bi, i) in cand:
        f, x = polish(model, T[i], bi, order, tgt[order], sig[order], res['P'][i, bi])
        if f > c0: f, x = c0, np.array([T[i].real, T[i].imag])
        key = (order, bi)
        if key not in best or f < best[key][0]: best[key] = (f, x)
    # grid-only best also included
    for order in order_set:
        c = chi2_of(res[order]["obs"], order, tgt[order], sig[order]); c = np.where(np.isfinite(c), c, np.inf)
        for bi in range(NB):
            if np.isfinite(c[:, bi]).any():
                i = np.argmin(c[:, bi]); key = (order, bi)
                if key not in best or c[i, bi] < best[key][0]: best[key] = (float(c[i, bi]), np.array([T[i].real, T[i].imag]))
    return best, nr


def default_tgt():
    return {o: np.array([DATA[o][k][0] for k in KEYS]) for o in (0, 1)}, {o: sigmas(o) for o in (0, 1)}


# ---------------- tasks
def load_models():
    ms = C.build_models()
    return [m for m in ms if m["P_net_complex"] == 2]


def task_main(mi):
    t0 = time.time()
    model = load_models()[mi]
    tgt, sig = default_tgt()
    best, nr = fit_model(model, tgt, sig, (0, 1), 120, 60, 20)
    rec = dict(id=model["id"], nroots_hist={int(k): int((nr == k).sum()) for k in np.unique(nr)}, orders={})
    for order in (0, 1):
        items = [(v[0], bi, v[1]) for (o, bi), v in best.items() if o == order]
        items.sort(key=lambda z: z[0])
        if not items: rec["orders"][("NO", "IO")[order]] = None; continue
        f, bi, x = items[0]
        tau = np.array([x[0]+1j*x[1]])
        r, _ = obs_all(model, tau)
        rr = r[order]
        rec["orders"][("NO", "IO")[order]] = dict(
            chi2_min=float(f), branch=int(bi), tau=[float(x[0]), float(x[1])], tau_abs=float(abs(tau[0])),
            obs={k: float(v) for k, v in zip(KEYS, rr["obs"][0, bi])}, sum_mnu_eV=float(rr["sum"][0, bi]), m_bb_eV=float(rr["mbb"][0, bi]),
            per_branch_chi2={int(b): float(v[0]) for (o, b), v in sorted(best.items()) if o == order})
    rec["time"] = time.time()-t0
    return rec


def task_control_neg(args):
    mi, targets = args
    model = load_models()[mi]
    T = make_grid(60, 30)
    cache = obs_all(model, T)
    sig = {o: sigmas(o) for o in (0, 1)}
    mins = []
    for tg in targets:
        tgt = {0: tg, 1: tg}
        best, _ = fit_model(model, tgt, sig, (0, 1), 60, 30, 5, cache=cache, pooled=True)
        mins.append(min(v[0] for v in best.values()) if best else np.inf)
    return mi, mins


def task_control_pos(args):
    mi, seed = args
    rng = np.random.default_rng(seed)
    model = load_models()[mi]
    while True:
        order = int(rng.integers(2))
        re, im = rng.uniform(-.5, .5), rng.uniform(0.87, 2.5)
        if abs(re+1j*im) < 1: continue
        o, nr = obs_all(model, np.array([re+1j*im]))
        a = o[order]["obs"][0]
        bis = np.nonzero(np.isfinite(a).all(1))[0]
        if len(bis): bi = int(rng.choice(bis)); break
    tgt_v = a[bi].copy(); sig = sigmas(order)
    tgt = {order: tgt_v}
    best, _ = fit_model(model, tgt, {order: sig}, (order,), 120, 60, 20)
    bb = min(best.values(), key=lambda v: v[0])
    ob, _ = obs_all(model, np.array([bb[1][0]+1j*bb[1][1]]))
    key = min(best, key=lambda k: best[k][0])
    rec_obs = ob[order]["obs"][0, key[1]]
    return dict(id=model["id"], order=("NO", "IO")[order], mock_tau=[re, im], mock_branch=bi, chi2_recovered=float(bb[0]),
                fit_tau=[float(bb[1][0]), float(bb[1][1])], fit_branch=int(key[1]), max_abs_obs_diff_sigma=float(np.abs((rec_obs-tgt_v)/sig).max()))


# ---------------- validation of solver on Feruglio Ex.1 content
def validate():
    ms = C.build_models()
    m = [x for x in ms if x["id"] == "A4_L3_k1_E[1:1,1':1,1'':1]"][0]
    rng = np.random.default_rng(5)
    taus = rng.uniform(-.5, .5, 12)+1j*rng.uniform(0.9, 2.0, 12)
    taus = taus[np.abs(taus) >= 1]
    # census route
    K = m["M_e"](taus, [np.ones(1)]*3)
    Ue, ok, nr, _ = charged_branches(K)
    # verified module route: Ye_mat rows (Y1,Y3,Y2),(Y2,Y1,Y3),(Y3,Y2,Y1) with a,b,c weights; same solver on its K
    K4 = A4L.Ye_mat(taus, 1.0, 1.0, 1.0)
    roots, n2 = solve_p(K4)
    worst = 0.0; worst_sv = 0.0; nmatch = 0; ntot = 0
    for t_, tau in enumerate(taus):
        for p in roots[t_]:
            w = np.sqrt(p/n2[t_])
            Me = A4L.Ye_mat(tau, w[0], w[1], w[2])[0]
            me, UL = A4L.lepton_diag(Me)
            ratio = me/me[2]; target = np.array([ME, MMU, MTAU])/MTAU
            worst_sv = max(worst_sv, np.abs(ratio/target-1).max())
            ntot += 1
            d = min(np.abs(np.abs(UL)-np.abs(Ue[t_, bi])).max() for bi in range(NB) if ok[t_, bi])
            worst = max(worst, d); nmatch += d < 1e-8
    # census M_e at its own roots: sv ratio check
    worst_sv2 = 0.0
    roots2, n22 = solve_p(K)
    for t_ in range(len(taus)):
        for p in roots2[t_]:
            Me = np.sqrt(p/n22[t_])[:, None]*K[t_]
            s = np.linalg.svd(Me, compute_uv=False)[::-1]
            worst_sv2 = max(worst_sv2, np.abs(s/s[2]/(np.array([ME, MMU, MTAU])/MTAU)-1).max())
    # PMNS convention check vs R03c takagi (conj) : report difference
    return dict(n_taus=len(taus), n_roots_total=ntot, n_roots_with_Ue_match=int(nmatch), worst_absUe_diff=float(worst),
                worst_sv_ratio_relerr_a4_route=float(worst_sv), worst_sv_ratio_relerr_census_route=float(worst_sv2),
                roots_per_tau=[len(r) for r in roots])


if __name__ == "__main__":
    T0 = time.time()
    models = load_models(); n = len(models)
    out = dict(spec="D1 stage1", n_models=n, chi2_pass=float(CHI2_PASS), data={str(o): {k: list(v) for k, v in DATA[o].items()} for o in DATA})
    print("validate solver ..."); out["solver_validation"] = validate(); print(out["solver_validation"], flush=True)
    with Pool(14) as pool:
        recs = pool.map(task_main, range(n), chunksize=1)
        print("main done", time.time()-T0, flush=True)
        out["models"] = recs
        pos = pool.map(task_control_pos, [(int(i), 100+i) for i in np.random.default_rng(7).choice(n, 6, replace=False)])
        for i, r_ in enumerate(pos): r_['spec_control'] = i < 3   # first 3 = the spec's 3; last 3 = extra
        out["control_positive"] = pos; print(pos, flush=True)
        rng = np.random.default_rng(11)
        N = 200
        tg = np.stack([rng.uniform(0.01, 0.05, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.2, 0.8, N), rng.uniform(0.01, 0.06, N), rng.uniform(0, 360, N)], 1)
        # key order KEYS = s13,s12,s23,r,delta
        res = pool.map(task_control_neg, [(mi, tg) for mi in range(n)], chunksize=1)
    mins = np.array([r[1] for r in sorted(res)])      # (n, N)
    best_per_target = mins.min(0)
    out["control_negative"] = dict(n_targets=N, frac_with_any_model_chi2_le_pass=float((best_per_target <= CHI2_PASS).mean()),
                                   median_best_chi2=float(np.median(best_per_target)), per_model_frac_pass=[float((mins[i] <= CHI2_PASS).mean()) for i in range(n)],
                                   grid="60x30, polish best 5 (pooled over branch/order)")
    surv = [r["id"] for r in recs if any(r["orders"][k] and r["orders"][k]["chi2_min"] <= CHI2_PASS for k in ("NO", "IO"))]
    out["survivors"] = surv
    out["min_chi2_overall"] = min(r["orders"][k]["chi2_min"] for r in recs for k in ("NO", "IO") if r["orders"][k])
    out["runtime_s"] = time.time()-T0
    os.makedirs(os.path.join(HERE, "..", "results"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "..", "results", "D1_stage1.json"), "w"), indent=1)
    print(f"{'id':40s} chi2NO chi2IO  tauNO  tauIO")
    for r in recs:
        f = lambda k: r["orders"][k]["chi2_min"] if r["orders"][k] else np.nan
        print(f"{r['id']:40s} {f('NO'):8.2f} {f('IO'):8.2f}")
    print("survivors", surv, "min chi2", out["min_chi2_overall"], "neg-control frac", out["control_negative"]["frac_with_any_model_chi2_le_pass"], "runtime", out["runtime_s"])
