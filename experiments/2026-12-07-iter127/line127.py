"""Iteration 127, as registered in docs/iterations/iter-127.md: the seed as a one-parameter slice."""
import numpy as np

ME = 0.51099895
D_MEAS = 1.29333236
R = 2.49
MODELS = {
    "M1 Borsanyi central": (2.52, -1.00),
    "M2 anchored r=2.49": (R * D_MEAS / (R - 1), -D_MEAS / (R - 1)),
}
QERR, EERR = (0.17 ** 2 + 0.24 ** 2) ** 0.5, (0.07 ** 2 + 0.14 ** 2) ** 0.5
ZSTAR = (2.38, 2.73)
DIRS = {
    "D1 Higgs vev (0,1,1,1)": (0, 1, 1, 1),
    "D2 alpha only (1,0,0,0)": (1, 0, 0, 0),
    "D3 light quarks, m_e fixed (0,0,1,1)": (0, 0, 1, 1),
    "D4 electron mass only (0,1,0,0)": (0, 1, 0, 0),
    "D5 quark-mass difference only (0,0,1,0)": (0, 0, 1, 0),
}
S = np.linspace(-3, 3, 1201)


def conds(q, e, a, b, c, d, zs):
    """boolean arrays over S for hydrogen, proton, deuteron (None if d == 0)"""
    q = np.atleast_1d(q)[:, None]; e = np.atleast_1d(e)[:, None]
    delta = q * np.exp(c * S) + e * np.exp(a * S)
    me = ME * np.exp(b * S)
    H = delta > me
    P = delta > -me
    Dn = (np.exp(d * S)[None, :] < zs) if d != 0 else None
    return H, P, Dn


def edges(mask):
    """lowest and highest s inside the mask of one draw, nan if empty; reported only if the set is an interval"""
    idx = np.where(mask)[0]
    if len(idx) == 0:
        return (np.nan, np.nan, True)
    lo, hi = S[idx[0]], S[idx[-1]]
    return (lo, hi, len(idx) == idx[-1] - idx[0] + 1)


def fmt(lo, hi):
    f = lambda v: ">=3 (scan edge)" if v >= 3 - 1e-9 else ("<=-3 (scan edge)" if v <= -3 + 1e-9 else f"{v:+.2f}")
    return f"[{f(lo)}, {f(hi)}]"


# L-G1
print("== L-G1: single-axis alpha thresholds of iteration 125 ==")
ok = True
for name, (q, e) in MODELS.items():
    x = (q - ME) / -e
    want = 2.01 if name.startswith("M1") else 1.90
    ok &= abs(x - want) <= 0.01
    print(f"   {name}: alpha limit x {x:.3f} (registered {want})")
print("L-G1:", "met" if ok else "NOT MET")

rng = np.random.default_rng(127)
N = 3000
print("\n== slices (s = ln of the multiplier along the direction; central value, then 16th-84th percentile of each edge over", N, "draws) ==")
inside = {}
for name, (q, e) in MODELS.items():
    print("\n#", name, f"(Q={q:.3f}, E={e:.3f} MeV)")
    qs = rng.normal(q, QERR, N); es = rng.normal(e, EERR, N)
    for dn, (a, b, c, d) in DIRS.items():
        for zi, zs in enumerate(ZSTAR):
            if d == 0 and zi == 1:
                continue
            H, P, Dn = conds(q, e, a, b, c, d, zs)
            hc = edges(H[0]); pc = edges(P[0])
            comb = H[0] & Dn[0] if Dn is not None else H[0]
            cc = edges(comb)
            label = f"{dn}" + (f", z*={zs}" if d != 0 else ", deuteron not informative")
            print(f" {label}")
            print(f"    hydrogen stable {fmt(hc[0], hc[1])}  proton stable {fmt(pc[0], pc[1])}", end="")
            if Dn is not None:
                dc = edges(Dn[0]); print(f"  deuteron bound {fmt(dc[0], dc[1])}", end="")
            print(f"\n    combined {fmt(cc[0], cc[1])}  (interval: {cc[2]})  s=0 inside: {bool(comb[600])}")
            if zi == 0:
                Hs, Ps, Dns = conds(qs, es, a, b, c, d, zs)
                cb = Hs & Dns if Dns is not None else Hs
                lo = np.array([edges(m)[0] for m in cb]); hi = np.array([edges(m)[1] for m in cb])
                pl = lambda v: f"{np.nanpercentile(v, 16):+.2f} to {np.nanpercentile(v, 84):+.2f}"
                print(f"    edges over draws: lower {pl(lo)}, upper {pl(hi)}; fraction of draws with s=0 inside: {cb[:, 600].mean():.2f}")
            if dn.startswith("D1"):
                inside[(name, zs)] = bool(comb[600])
print("\n== L-G2: along D1 the physical point lies inside the combined window ==")
print(all(inside.values()), inside)
