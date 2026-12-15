"""R03b -- Feruglio A4 modular SEE-SAW model (Example 3, arXiv:1706.08749 eq 50-52) fit to neutrino data. FROZEN SPEC.
Params: tau, g2/g1 (complex; g1=1, Lambda=1); alpha/gamma, beta/gamma fixed per tau by m_e/m_mu, m_mu/m_tau (2-d Newton root find).
Stage 1: chi2 over {r, s12^2, s13^2, s23^2} (4 params, 4 observables), all 6 PMNS row permutations, NO (primary) and IO.
Stage 2: held-out delta_CP, Majorana phases, absolute masses (scale from Delta m^2_3l) over distinct clusters with chi2_cal<4.
Run: .venv/bin/python experiments/R03b_seesaw_fit.py   (data constants identical to R03a_weinberg_tau.py)
"""
import itertools, json, sys, time, warnings
import numpy as np
sys.path.insert(0, "experiments")
import a4_lepton_model as M
warnings.filterwarnings("ignore")
T0 = time.time()
rng = np.random.default_rng(20260714)

# ---------------- data (same numbers/symmetrisation as R03a; IO analogues from the same NuFIT 6.0 IC24 rows)
def mk(dm21, dm3l, s12, s13, s23, s23sig, dcp, dcpsig, s13sig):
    r0 = dm21/dm3l
    return {"r": (r0, r0*np.hypot(0.19/dm21*1e0*1.0, 0.020/dm3l*1e3*1e0) if False else None)}
rNO = 7.49e-5/2.513e-3
DATA = {
    "NO": {"r": (rNO, rNO*np.hypot(0.19/7.49, 0.020/2.513)), "s12": (0.308, 0.0115), "s13": (0.02215, 0.00057),
           "s23": (0.470, 0.015), "delta": (212.0, 34.0), "dm3l": 2.513e-3},
    "IO": {"r": (7.49e-5/2.484e-3, 7.49e-5/2.484e-3*np.hypot(0.19/7.49, 0.020/2.484)), "s12": (0.308, 0.0115),
           "s13": (0.02231, 0.00056), "s23": (0.550, 0.0135), "delta": (274.0, 23.5), "dm3l": 2.484e-3},
}
ME, MMU, MTAU = 0.51099895, 105.6583755, 1776.93
T1, T2 = np.log(ME/MMU), np.log(MMU/MTAU)
PERMS = list(itertools.permutations(range(3)))
KEYS = (("r", "r"), ("s12", "s12sq"), ("s13", "s13sq"), ("s23", "s23sq"))

# ---------------- matrices from an arbitrary Y triplet (same structure as a4_lepton_model; g1=1, Lambda=1, gamma=1)
def Ye_Y(Y, a, b):
    Y1, Y2, Y3 = Y
    Me = np.zeros(Y1.shape + (3, 3), complex)
    Me[..., 0, :] = a[..., None]*np.stack([Y1, Y3, Y2], -1)
    Me[..., 1, :] = b[..., None]*np.stack([Y2, Y1, Y3], -1)
    Me[..., 2, :] = np.stack([Y3, Y2, Y1], -1)
    return Me

def Mnu_Y(Y, g2):
    Y1, Y2, Y3 = Y
    p, m = -1+g2, -1-g2
    Yn = np.zeros(Y1.shape + (3, 3), complex)
    Yn[..., 0, :] = np.stack([2*Y1, p*Y3, m*Y2], -1)
    Yn[..., 1, :] = np.stack([m*Y3, 2*Y2, p*Y1], -1)
    Yn[..., 2, :] = np.stack([p*Y2, m*Y1, 2*Y3], -1)
    MR = np.zeros(Y1.shape + (3, 3), complex)
    MR[..., 0, :] = np.stack([2*Y1, -Y3, -Y2], -1)
    MR[..., 1, :] = np.stack([-Y3, 2*Y2, -Y1], -1)
    MR[..., 2, :] = np.stack([-Y2, -Y1, 2*Y3], -1)
    return -np.swapaxes(Yn, -1, -2) @ np.linalg.solve(MR, Yn)

# ---------------- (alpha/gamma, beta/gamma) root find: Newton on x=(ln a, ln b), batched, active-set
def _F(Y, x):
    Mx = np.nan_to_num(Ye_Y(Y, np.exp(x[:, 0]), np.exp(x[:, 1])), nan=1.0, posinf=1e30, neginf=-1e30)
    s = np.linalg.svd(Mx, compute_uv=False)  # descending
    return np.stack([np.log(s[:, 2]/s[:, 1]) - T1, np.log(s[:, 1]/s[:, 0]) - T2], -1)

def newton_ab(Y, x0, iters=60, tol=1e-10):
    x = x0.copy(); N = x.shape[0]; ok = np.zeros(N, bool); h = 1e-6
    act = np.arange(N)
    for _ in range(iters):
        if act.size == 0: break
        Ya = Y[:, act]; xa = x[act]
        F = _F(Ya, xa)
        done = np.isfinite(F).all(1) & (np.abs(F).max(1) < tol)
        ok[act[done]] = True
        keep = ~done & np.isfinite(F).all(1)
        act, Ya, xa, F = act[keep], Ya[:, keep], xa[keep], F[keep]
        if act.size == 0: break
        J = np.zeros((act.size, 2, 2))
        for k in range(2):
            xp = xa.copy(); xp[:, k] += h
            J[:, :, k] = (_F(Ya, xp) - F)/h
        det = J[:, 0, 0]*J[:, 1, 1] - J[:, 0, 1]*J[:, 1, 0]
        good = np.isfinite(det) & (np.abs(det) > 1e-14)
        d = np.zeros_like(F)
        d[good, 0] = (J[good, 1, 1]*F[good, 0] - J[good, 0, 1]*F[good, 1])/det[good]
        d[good, 1] = (-J[good, 1, 0]*F[good, 0] + J[good, 0, 0]*F[good, 1])/det[good]
        nrm = np.abs(d).max(1, keepdims=True)
        d = d*np.minimum(1.0, 1.0/np.maximum(nrm, 1e-300))   # clip step to 1 in log space
        xn = np.clip(xa - d, -14, 14)
        x[act] = xn
        act = act[good]
    return x, ok

STARTS = np.array([(u, v) for u in (-4.0, -1.0, 1.5, 4.0) for v in (-4.0, -1.0, 1.5, 4.0)])

def solve_ab(Y):
    """multi-start; returns (a,b,feasible, n_distinct_roots_flag). Root choice: converged root with smallest |ln a|+|ln b|."""
    N = Y.shape[1]; S = len(STARTS)
    Yr = np.repeat(Y, S, axis=1); x0 = np.tile(STARTS, (N, 1))
    x, ok = newton_ab(Yr, x0)
    x = x.reshape(N, S, 2); ok = ok.reshape(N, S) & (np.abs(x).max(2) < 13.5)
    cost = np.where(ok, np.abs(x).sum(2), np.inf)
    j = np.argmin(cost, 1); xb = x[np.arange(N), j]; feas = ok.any(1)
    # multiplicity: count distinct roots (rounded) per tau
    nroots = np.zeros(N, int)
    for i in np.where(feas)[0][:0]: pass
    r = np.round(x*50).astype(int)
    for k in range(S):
        pass
    return np.exp(xb[:, 0]), np.exp(xb[:, 1]), feas, x, ok

def n_distinct_roots(x, ok):
    out = np.zeros(x.shape[0], int)
    for i in range(x.shape[0]):
        pts = x[i][ok[i]]
        if len(pts) == 0: continue
        cl = []
        for p in pts:
            if not any(np.abs(p-q).max() < 1e-4 for q in cl): cl.append(p)
        out[i] = len(cl)
    return out

# ---------------- observables
def core(Y, a, b, g2):
    def fix(z):
        z = np.array(z); bad = ~np.isfinite(z).all((-1, -2)) | (np.abs(np.nan_to_num(z, nan=1e30)).max((-1, -2)) > 1e8)
        z[bad] = np.diag([1.0, 2.0, 3.0]); return z
    try: Mn_ = Mnu_Y(Y, g2)
    except np.linalg.LinAlgError: Mn_ = np.full(Y.shape[1:] + (3, 3), np.nan)
    me, UL = M.lepton_diag(fix(Ye_Y(Y, a, b)))
    mn, Un = M._takagi(fix(Mn_))
    ms, Us, normal = M.label_masses(mn, Un)
    return me, UL, ms, Us, normal

def assemble(c, perm):
    return M._assemble(*c, list(perm))

def pulls(o, ordr):
    d = DATA[ordr]
    return np.stack([(o[k2] - d[k][0])/d[k][1] for k, k2 in KEYS], -1)

def valid_mask(c, o, ordr, feas=None):
    v = (c[4] == (ordr == "NO")) & np.isfinite(o["r"]) & np.isfinite(o["s12sq"]) & np.isfinite(o["s13sq"]) & np.isfinite(o["s23sq"]) \
        & (o["s12sq"] > 0) & (o["s23sq"] > 0)
    return v if feas is None else v & feas

def tau_domain(N):
    out = []
    while sum(len(t) for t in out) < N:
        t = rng.uniform(-0.5, 0.5, 4*N) + 1j*rng.uniform(np.sqrt(3)/2, 3.0, 4*N)
        out.append(t[np.abs(t) >= 1.0])
    return np.concatenate(out)[:N]

def rand_g2(N):
    return 10**rng.uniform(-2, 2, N)*np.exp(2j*np.pi*rng.uniform(0, 1, N))

# ---------------- batched Levenberg-Marquardt polish (warm-started root find)
def residual(x, ab, perm, ordr):
    bad = ~np.isfinite(x).all(1) | (np.abs(x) > 1e4).any(1)
    x = np.where(bad[:, None], np.array([0.1, 1.2, 0.1, 0.1]), x)
    low = x[:, 1] <= 0.3
    tau = x[:, 0] + 1j*np.maximum(x[:, 1], 0.3); g2 = x[:, 2] + 1j*x[:, 3]
    Y = M._Ys(tau)
    lab, ok = newton_ab(Y, np.log(ab), iters=25)
    a, b = np.exp(lab[:, 0]), np.exp(lab[:, 1])
    c = core(Y, a, b, g2); o = assemble(c, perm)
    res = pulls(o, ordr)
    v = valid_mask(c, o, ordr, ok & ~low & ~bad) & np.isfinite(res).all(-1)
    res = np.where(v[:, None], res, 1e3)
    return res, lab, v

def lm(x, ab, perm, ordr, iters=300):
    x = x.copy(); ab = ab.copy(); N = len(x)
    f, lab, v = residual(x, ab, perm, ordr); ab = np.exp(lab)
    cost = (f**2).sum(1); lam = np.full(N, 1e-2)
    for it in range(iters):
        J = np.zeros((N, 4, 4))
        for k in range(4):
            h = 1e-6*(1+np.abs(x[:, k])); xp = x.copy(); xp[:, k] += h
            fp, _, _ = residual(xp, ab, perm, ordr)
            J[:, :, k] = (fp - f)/h[:, None]
        JT = np.swapaxes(J, 1, 2); A = JT@J; g = (JT@f[..., None])[..., 0]
        A = A + lam[:, None, None]*(np.einsum('nii->ni', A)[:, :, None]*np.eye(4) + 1e-12*np.eye(4))
        try:
            d = -np.linalg.solve(A, g[..., None])[..., 0]
        except np.linalg.LinAlgError:
            d = -g
        d = np.where(np.isfinite(d), d, 0)
        xn = x + d
        fn, labn, vn = residual(xn, ab, perm, ordr); cn = (fn**2).sum(1)
        imp = (cn < cost) & vn
        x = np.where(imp[:, None], xn, x); f = np.where(imp[:, None], fn, f); cost = np.where(imp, cn, cost)
        ab = np.where(imp[:, None], np.exp(labn), ab)
        lam = np.where(imp, np.maximum(lam*0.3, 1e-9), np.minimum(lam*5, 1e8))
        if it > 20 and (np.abs(d).max(1)[imp].max() if imp.any() else 0) < 1e-12: break
    return x, ab, cost

def reduce_tau(t):
    for _ in range(50):
        t = t - np.round(t.real)
        if abs(t) < 1: t = -1/t
        else: break
    return t

def full_point(tau, g2, perm, ordr, ab=None):
    """single-point evaluation; ab=None -> multi-start root find (default branch), else Newton from warm (a,b) (stays on that branch)."""
    Y = M._Ys(np.array([tau]))
    if ab is None:
        a, b, feas, _, _ = solve_ab(Y)
    else:
        x, ok = newton_ab(Y, np.log(np.array([ab], float)), iters=60)
        a, b, feas = np.exp(x[:, 0]), np.exp(x[:, 1]), ok
    c = core(Y, a, b, np.array([g2])); o = assemble(c, perm)
    return o, a[0], b[0], bool(feas[0]), c

# =====================================================================================================
def main():
    out = {"data": {k: {kk: (list(vv) if isinstance(vv, tuple) else vv) for kk, vv in v.items()} for k, v in DATA.items()},
           "spec": "R03b frozen; NO primary; g1=1; alpha/gamma,beta/gamma solved per tau; r uses model def |m3^2-(m1^2+m2^2)/2| (as R03a)"}
    # ---- sanity: Y-based pipeline reproduces a4_lepton_model.observables at the paper benchmark
    t0 = np.array([0.008+0.98j]); p0 = (15.3, 0.054, 1.0, 1.0, 0.029j)
    oref = M.observables(t0, *p0)
    cc = core(M._Ys(t0), np.array([15.3]), np.array([0.054]), np.array([0.029j])); oo = assemble(cc, (0, 1, 2))
    out["sanity_vs_a4_lepton_model"] = float(max(abs(oo[k][0]-oref[k][0]) for k in ("r", "s12sq", "s13sq", "s23sq", "delta")))
    print("sanity |pipeline - a4_lepton_model| =", out["sanity_vs_a4_lepton_model"])

    # ---- screening sample: tau uniform in domain, 3 random g2 per tau
    NT = 20000
    tau = tau_domain(NT); Y = M._Ys(tau)
    a, b, feas, xr, okr = solve_ab(Y)
    nr = n_distinct_roots(xr, okr)
    out["root_find"] = {"n_tau": NT, "feasible_fraction": float(feas.mean()), "taus_with_>1_distinct_roots": int((nr > 1).sum()),
                        "taus_with_exactly_1": int((nr == 1).sum()), "n_roots_histogram": {int(k): int((nr == k).sum()) for k in np.unique(nr)}, "root_choice_rule": "converged root with smallest |ln a|+|ln b|",
                        "seconds": time.time()-T0}
    print("root find", out["root_find"], flush=True)
    G = 3
    TS = np.repeat(tau, G); YS = np.repeat(Y, G, axis=1); AS = np.repeat(a, G); BS = np.repeat(b, G); FS = np.repeat(feas, G)
    G2 = rand_g2(len(TS))
    cS = core(YS, AS, BS, G2)
    oS = {p: assemble(cS, p) for p in PERMS}

    # ---- (iii) fraction within 3 sigma (first g2 draw per tau, one sample per tau) ; matched random-Y control
    def frac3(oP, c, ordr, feasm):
        res = {}
        any_ = np.zeros(len(feasm), bool)
        for p in PERMS:
            pl = np.abs(pulls(oP[p], ordr)); ok3 = valid_mask(c, oP[p], ordr, feasm) & (pl < 3).all(-1)
            res[str(p)] = ok3.copy(); any_ |= ok3
        return res, any_
    sel = np.arange(0, len(TS), G)
    csel = tuple(z[sel] for z in cS); oSel = {p: {k: (v[sel] if hasattr(v, "__len__") else v) for k, v in oS[p].items()} for p in PERMS}
    # control: random complex triplets
    Yc = rng.normal(size=(3, NT)) + 1j*rng.normal(size=(3, NT))
    ac, bc, fc, _, _ = solve_ab(Yc)
    g2c = rand_g2(NT)
    cC = core(Yc, ac, bc, g2c); oC = {p: assemble(cC, p) for p in PERMS}
    f3 = {"n_samples": NT, "model": {}, "control": {}}
    for ordr in ("NO", "IO"):
        r1, any1 = frac3(oSel, csel, ordr, feas); r2, any2 = frac3(oC, cC, ordr, fc)
        f3["model"][ordr] = {"identity_perm": float(r1[str(PERMS[0])].mean()), "any_of_6_perms": float(any1.mean()),
                             "count_any": int(any1.sum()), "per_perm": {k: float(v.mean()) for k, v in r1.items()}}
        f3["control"][ordr] = {"identity_perm": float(r2[str(PERMS[0])].mean()), "any_of_6_perms": float(any2.mean()),
                               "count_any": int(any2.sum()), "per_perm": {k: float(v.mean()) for k, v in r2.items()}}
    out["frac_3sigma_all4"] = f3
    print("frac 3sigma", json.dumps(f3["model"]["NO"]["any_of_6_perms"]), json.dumps(f3["control"]["NO"]["any_of_6_perms"]),
          "t=%.0fs" % (time.time()-T0), flush=True)

    # ---- Stage 1: starts + LM, per ordering & permutation
    out["stage1"] = {}
    allsol = {"NO": [], "IO": []}
    best_overall = {}
    n_starts_each = 400
    for ordr in ("NO", "IO"):
        out["stage1"][ordr] = {}
        for p in PERMS:
            o = oS[p]; c2 = (pulls(o, ordr)**2).sum(-1); v = valid_mask(cS, o, ordr, FS)
            c2 = np.where(v, c2, np.inf)
            idx_valid = np.where(v)[0]
            if len(idx_valid) == 0:
                out["stage1"][ordr][str(p)] = {"best_chi2": None, "note": "no valid screening sample"}; continue
            nbest = min(200, len(idx_valid)); ib = np.argsort(c2)[:nbest]
            ir = rng.choice(idx_valid, size=min(n_starts_each-nbest, len(idx_valid)), replace=False)
            st = np.unique(np.concatenate([ib, ir]))
            x0 = np.stack([TS[st].real, TS[st].imag, G2[st].real, G2[st].imag], -1)
            ab0 = np.stack([AS[st], BS[st]], -1)
            xf, abf, cf = lm(x0, ab0, p, ordr)
            out["stage1"][ordr][str(p)] = {"best_chi2": float(cf.min()), "n_starts": int(len(st)), "n_chi2_lt4": int((cf < 4).sum()),
                                            "n_chi2_lt_0.01": int((cf < 0.01).sum())}
            # collect all chi2<4 polished endpoints (same root branch as the LM path); map tau to fundamental domain
            for i in np.where(cf < 4.0)[0]:
                t = xf[i, 0] + 1j*xf[i, 1]; g = xf[i, 2] + 1j*xf[i, 3]
                oo, aa, bb, fe, cc_ = full_point(t, g, p, ordr, ab=abf[i])
                if not (fe and valid_mask(cc_, oo, ordr)[0]): continue
                c_orig = float((pulls(oo, ordr)**2).sum()); pick = (t, oo, aa, bb, cc_, c_orig)
                tr = reduce_tau(t)
                if abs(tr - t) > 1e-12:
                    Yr_ = M._Ys(np.array([tr])); _, _, _, xr_, okr_ = solve_ab(Yr_)
                    for rt in xr_[0][okr_[0]]:
                        o2, a2, b2, fe2, c2 = full_point(tr, g, p, ordr, ab=np.exp(rt))
                        if fe2 and valid_mask(c2, o2, ordr)[0]:
                            ch2 = float((pulls(o2, ordr)**2).sum())
                            if abs(ch2 - c_orig) < 1e-4: pick = (tr, o2, a2, b2, c2, ch2); break
                tt, o_, a_, b_, c_, ch = pick
                allsol[ordr].append(dict(perm=p, tau=tt, g2=g, chi2=ch, o=o_, a=a_, b=b_, reduced=(tt == tr), in_domain=bool(abs(tt.real) <= 0.5+1e-9 and abs(tt) >= 1-1e-9)))
            print(ordr, p, out["stage1"][ordr][str(p)], "t=%.0fs" % (time.time()-T0), flush=True)
    # ---- clustering
    DN = DATA
    out["clusters"] = {}
    best_pt = None
    for ordr in ("NO", "IO"):
        cl = []
        for s in sorted(allsol[ordr], key=lambda z: z["chi2"]):
            vec = np.array([s["tau"].real, s["tau"].imag, s["g2"].real, s["g2"].imag, np.log(s["a"]), np.log(s["b"])])
            for c in cl:
                if c["perm"] == s["perm"] and np.linalg.norm(vec - c["vec"]) < 1e-3*(1+np.linalg.norm(c["vec"])):
                    c["n"] += 1; break
            else:
                cl.append(dict(perm=s["perm"], vec=vec, s=s, n=1))
        lst = []
        for c in cl:
            s = c["s"]; o = s["o"]; ms = o["m"][0]
            if ordr == "NO": sc = np.sqrt(DN["NO"]["dm3l"]/(ms[2]**2-ms[0]**2)); mlight = sc*ms[0]
            else: sc = np.sqrt(DN["IO"]["dm3l"]/(ms[1]**2-ms[2]**2)); mlight = sc*ms[2]
            lst.append(dict(perm=list(c["perm"]), chi2=s["chi2"], tau=[s["tau"].real, s["tau"].imag], g2_over_g1=[s["g2"].real, s["g2"].imag],
                            alpha_over_gamma=float(s["a"]), beta_over_gamma=float(s["b"]), n_hits=c["n"],
                            r=float(o["r"][0]), s12=float(o["s12sq"][0]), s13=float(o["s13sq"][0]), s23=float(o["s23sq"][0]),
                            delta_deg=float(np.degrees(o["delta"][0])), a21_over_pi=float(o["a21"][0]/np.pi), a31_over_pi=float(o["a31"][0]/np.pi),
                            m_lightest_eV=float(mlight), sum_mnu_eV=float(sc*ms.sum()),
                            masses_eV=[float(sc*m_) for m_ in ms]))
        out["clusters"][ordr] = lst
        lst.sort(key=lambda z: z["chi2"])
        dl = [z["delta_deg"] for z in lst]; sm = [z["sum_mnu_eV"] for z in lst]
        def circ_dev(d, c0): return abs((d - c0 + 180) % 360 - 180)
        conv = [z for z in lst if z["chi2"] < 0.01]
        def mirror_classes(zs):
            keys = set()
            for z in zs:
                d = z["delta_deg"]; keys.add((tuple(z["perm"]), round(min(d, 360-d), 3), round(z["sum_mnu_eV"], 5)))
            return len(keys)
        out.setdefault("stage2_summary", {})[ordr] = {
            "n_clusters_chi2_lt_0.01_converged": len(conv), "n_converged_mod_CP_mirror": mirror_classes(conv), "n_chi2lt4_mod_CP_mirror": mirror_classes(lst),
            "converged_delta_deg": sorted(round(z["delta_deg"], 2) for z in conv),
            "converged_sum_mnu_eV_min_max": [min(z["sum_mnu_eV"] for z in conv), max(z["sum_mnu_eV"] for z in conv)] if conv else None,
            "converged_m_lightest_eV_min_max": [min(z["m_lightest_eV"] for z in conv), max(z["m_lightest_eV"] for z in conv)] if conv else None,
            "converged_n_per_perm": {str(p): sum(1 for z in conv if tuple(z["perm"]) == p) for p in PERMS},
            "n_clusters_chi2_lt4": len(lst),
            "n_clusters_per_perm": {str(p): sum(1 for z in lst if tuple(z["perm"]) == p) for p in PERMS},
            "delta_deg_min_max": [min(dl), max(dl)] if dl else None, "delta_deg_all": dl,
            "sum_mnu_eV_min_max": [min(sm), max(sm)] if sm else None,
            "m_lightest_eV_min_max": [min(z["m_lightest_eV"] for z in lst), max(z["m_lightest_eV"] for z in lst)] if lst else None,
            "n_delta_within_1sigma_of_data": sum(1 for d in dl if circ_dev(d, DATA[ordr]["delta"][0]) <= DATA[ordr]["delta"][1]),
            "n_delta_within_2sigma_of_data": sum(1 for d in dl if circ_dev(d, DATA[ordr]["delta"][0]) <= 2*DATA[ordr]["delta"][1]),
            "frac_sum_mnu_lt_0.12": float(np.mean([s_ < 0.12 for s_ in sm])) if sm else None}
        if lst: best_pt = best_pt if (best_pt and ordr == "IO") else (lst[0] if ordr == "NO" else best_pt)
    out["best_NO"] = out["clusters"]["NO"][0] if out["clusters"]["NO"] else None
    out["best_IO"] = out["clusters"]["IO"][0] if out["clusters"]["IO"] else None

    # ---- Jacobian rank at best NO point (fall back to best IO), central differences of the 4 pulls
    for ordr in ("NO", "IO"):
        b0 = out["best_" + ordr]
        if b0 is None: continue
        p = tuple(b0["perm"]); x0 = np.array([*b0["tau"], *b0["g2_over_g1"]])
        def pv(x):
            o, _, _, fe, c = full_point(x[0]+1j*x[1], x[2]+1j*x[3], p, ordr)
            return pulls(o, ordr)[0]
        h = 1e-6; Jc = np.stack([(pv(x0+h*np.eye(4)[k]) - pv(x0-h*np.eye(4)[k]))/(2*h) for k in range(4)], 1)
        sv = np.linalg.svd(Jc, compute_uv=False)
        out["jacobian_" + ordr] = {"perm": list(p), "singular_values": sv.tolist(), "rank_tol_1e-6_rel": int((sv > 1e-6*sv[0]).sum()),
                                   "rank_tol_1e-3_rel": int((sv > 1e-3*sv[0]).sum()), "cond": float(sv[0]/sv[-1]), "det": float(np.linalg.det(Jc))}
    out["seconds"] = time.time() - T0
    json.dump(out, open("results/R03b_seesaw.json", "w"), indent=1, default=float)
    print("done %.0fs" % out["seconds"])
    for ordr in ("NO", "IO"):
        print(ordr, {k: v for k, v in out["stage2_summary"][ordr].items() if k != "delta_deg_all"})
        print(ordr, "per-perm best chi2", {k: (v["best_chi2"] if "best_chi2" in v else None) for k, v in out["stage1"][ordr].items()})
        print(ordr, "jac", out.get("jacobian_" + ordr))

if __name__ == "__main__":
    main()
