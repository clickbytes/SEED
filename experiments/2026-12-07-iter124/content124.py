"""Iteration 124, as registered in docs/iterations/iter-124.md: enumeration of anomaly-free chiral sets.

Fields: left-handed Weyl multiplets (colour 1/3/3bar, SU(2) dimension 1/2, hypercharge k/6, |k| <= 12).
Meet-in-the-middle over groups of identical types; filters applied afterwards.
"""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np

TYPES = [(0, 1), (0, 2), (1, 1), (2, 1), (1, 2), (2, 2)]        # (colour code 0=1, 1=3, 2=3bar ; SU(2) dim)
NAME = {0: "1", 1: "3", 2: "3b"}
CDIM = {0: 1, 1: 3, 2: 3}
KMAX = 12
conjc = {0: 0, 1: 2, 2: 1}
def tname(t): return f"({NAME[TYPES[t][0]]},{TYPES[t][1]})"
def vals(t): return [k for k in range(-KMAX, KMAX + 1) if not (t == 0 and k == 0)]    # sterile singlet excluded
def coef(t):
    c, d = TYPES[t]
    return (d if c else 0, CDIM[c] if d == 2 else 0, CDIM[c] * d)                  # SU3^2U1, SU2^2U1, gravitational/cubic weight

def skeleton_ok(sk):
    s3 = sum(TYPES[t][1] * (1 if TYPES[t][0] == 1 else -1 if TYPES[t][0] == 2 else 0) for t in sk)
    doublets = sum(CDIM[TYPES[t][0]] for t in sk if TYPES[t][1] == 2)
    return s3 == 0 and doublets % 2 == 0

OFF = 4000; P = 8001; OFF4 = 400000; P4 = 800001
def key(v): return (((v[:, 0] + OFF) * P + (v[:, 1] + OFF)) * P + (v[:, 2] + OFF)) * P4 + (v[:, 3] + OFF4)

def half(groups):
    """groups: list of (type, mult). Returns (rows of k concatenated in group order, 4-vectors)."""
    K = np.zeros((1, 0), dtype=np.int64); V = np.zeros((1, 4), dtype=np.int64)
    for t, m in groups:
        arr = np.array(list(itertools.combinations_with_replacement(vals(t), m)), dtype=np.int64)
        c1, c2, c3 = coef(t)
        s1 = arr.sum(1); s3 = (arr ** 3).sum(1)
        gv = np.stack([c1 * s1, c2 * s1, c3 * s1, c3 * s3], 1)
        K = np.concatenate([np.repeat(K, len(arr), 0), np.tile(arr, (len(K), 1))], 1)
        V = np.repeat(V, len(arr), 0) + np.tile(gv, (len(V), 1))
    return K, V

def solve_skeleton(sk):
    """All ordered-within-group solutions of the five anomaly equations (linear and cubic) for one skeleton; rows of k in skeleton order."""
    groups = [(t, sk.count(t)) for t in sorted(set(sk))]
    sizes = [math.comb(len(vals(t)) + m - 1, m) for t, m in groups]
    order = sorted(range(len(groups)), key=lambda i: -sizes[i]); A, B, sa, sb = [], [], 1, 1
    for i in order:                                     # greedy balance
        if sa <= sb: A.append(groups[i]); sa *= sizes[i]
        else: B.append(groups[i]); sb *= sizes[i]
    if not A or not B:
        (A if not A else B).clear()
        A, B = (groups[:1], groups[1:]) if len(groups) > 1 else (groups, [])
    KA, VA = half(A)
    if B: KB, VB = half(B)
    else: KB, VB = np.zeros((1, 0), dtype=np.int64), np.zeros((1, 4), dtype=np.int64)
    kb = key(VB); idx = np.argsort(kb, kind="stable"); kbs = kb[idx]
    ka = key(-VA)
    lo = np.searchsorted(kbs, ka, "left"); hi = np.searchsorted(kbs, ka, "right"); cnt = hi - lo
    ia = np.repeat(np.arange(len(ka)), cnt)
    if len(ia) == 0: return np.zeros((0, len(sk)), dtype=np.int64)
    offs = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    ib = idx[np.repeat(lo, cnt) + offs]
    rows = np.concatenate([KA[ia], KB[ib]], 1)            # columns in the order of A groups then B groups
    gtypes = [t for t, m in A + B for _ in range(m)]
    # reorder columns into sorted skeleton order
    pos = sorted(range(len(gtypes)), key=lambda i: gtypes[i])
    return rows[:, pos]

def chiral_mask(sk, rows):
    n = len(sk); ok = np.ones(len(rows), dtype=bool)
    for i in range(n):
        for j in range(i + 1, n):
            ci, di = TYPES[sk[i]]; cj, dj = TYPES[sk[j]]
            if conjc[ci] == cj and di == dj: ok &= ~(rows[:, i] + rows[:, j] == 0)
    return ok

def canon(sk, row):
    a = tuple(sorted(zip(sk, row.tolist()))); b = tuple(sorted((t, -k) for t, k in a))
    return min(a, b)

def primitive(row): return math.gcd(*[abs(int(x)) for x in row]) == 1 if len(row) else False

def gen_sets(n):
    out = set()
    for sk in itertools.combinations_with_replacement(range(6), n):
        if not skeleton_ok(sk): continue
        rows = solve_skeleton(list(sk))
        if len(rows) == 0: continue
        rows = rows[chiral_mask(sk, rows)]
        rows = rows[(np.abs(rows).sum(1) > 0)]
        for r in rows:
            if primitive(r): out.add(canon(sk, r))
    return out

def fields(S): return [(TYPES[t][0], TYPES[t][1], k) for t, k in S]

def yukawa_terms(S, h):
    f = fields(S); terms = []
    for a in range(len(f)):
        for b in range(len(f)):
            if f[a][1] == 2 and f[b][1] == 1 and ((f[a][0], f[b][0]) in ((0, 0), (1, 2), (2, 1))):
                s = f[a][2] + f[b][2]
                if s == -h: terms.append((a, b, +1))        # with H
                elif s == h: terms.append((a, b, -1))       # with H dagger
    return terms

def mass_h(S):
    n = len(S); res = []
    for h in range(1, KMAX + 1):
        cov = set(); 
        for a, b, s in yukawa_terms(S, h): cov.update((a, b))
        if len(cov) == n: res.append(h)
    return res

def accidental(S, h):
    n = len(S); T = yukawa_terms(S, h)
    M = np.zeros((len(T), n + 1))
    for r, (a, b, s) in enumerate(T): M[r, a] += 1; M[r, b] += 1; M[r, n] += s
    rank = np.linalg.matrix_rank(M) if len(T) else 0
    return (n + 1) - rank - 1

BASE10 = {(1, 2, 1): 1, (2, 1, -4): 1, (0, 1, 6): 1}; BASE5 = {(2, 1, 2): 1, (0, 2, -3): 1}
def su5(S):
    f = sorted(fields(S))
    for p in range(1, 13):
        for q in range(1, 13):
            for sg in (1, -1):
                lam = F(sg * p, q)
                a = sum(1 for x in f if x[:2] == (1, 2)); b = sum(1 for x in f if x[:2] == (2, 1) and False) 
                want = []
                nten = sum(1 for x in f if x[:2] == (1, 2)); nfive = sum(1 for x in f if x[:2] == (0, 2))
                for _ in range(nten): want += [(c, d, lam * k) for (c, d, k) in BASE10]
                for _ in range(nfive): want += [(c, d, lam * k) for (c, d, k) in BASE5]
                if sorted(want) == sorted((c, d, F(k)) for c, d, k in f): return True
    return False

def charges(S, h):
    """Standard Model skeleton only. Try both signs sigma of y; keep those where the Yukawa pattern is that of the erratum of iteration 115:
    u^c through H (k_Q + k_u = -h), d^c and e^c through H-dagger (k_Q + k_d = +h, k_L + k_e = +h), an optional neutral singlet through H (k_L + k_n = -h).
    Returns None if the skeleton differs, else a list of (sigma, q_p, q_n, q_e, q_H, q_D) for the signs that fit; y normalised to Y_H = 1/2."""
    f = fields(S); typ = sorted((c, d) for c, d, _ in f)
    base = sorted([(1, 2), (2, 1), (2, 1), (0, 2), (0, 1)])
    if typ != base and typ != sorted(base + [(0, 1)]): return None
    out = []
    for sg in (1, -1):
        q = sg * [k for c, d, k in f if (c, d) == (1, 2)][0]; l = sg * [k for c, d, k in f if (c, d) == (0, 2)][0]
        cs = [sg * k for c, d, k in f if (c, d) == (2, 1)]; ss = [sg * k for c, d, k in f if (c, d) == (0, 1)]
        ok_u = sum(1 for x in cs if q + x == -h) == 1 and sum(1 for x in cs if q + x == h) == 1
        e_ok = [x for x in ss if l + x == h]; n_ok = [x for x in ss if l + x == -h]
        ok_l = len(e_ok) == 1 and (len(ss) == 1 or (len(ss) == 2 and len(n_ok) == 1))
        if ok_u and ok_l:
            yq, yl = F(q, 2 * h), F(l, 2 * h)
            Qu, Qd, Qe = F(1, 2) + yq, F(-1, 2) + yq, F(-1, 2) + yl
            qp, qn = 2 * Qu + Qd, Qu + 2 * Qd
            out.append((sg, qp, qn, Qe, qp + Qe, qp + qn + Qe))
    return out

def describe(S): return " ".join(f"{tname(t)}{k:+d}" for t, k in S)

if __name__ == "__main__":
    t0 = time.time()
    SM = tuple(sorted([(4, 1), (3, -4), (3, 2), (1, -3), (0, 6)]))
    SM = min(SM, tuple(sorted((t, -k) for t, k in SM)))
    # ---- controls K2 (filters) ----
    sk = [4, 3, 3, 1, 0]
    rows = solve_skeleton(sk)
    obs = np.array([[1, -4, 2, -3, 6]])
    print("== controls ==")
    # planted vector-like pair: SM plus (1,1,+3) and (1,1,-3): anomalies still cancel, chirality must reject it
    sk7 = sorted(sk + [0, 0]); r7 = np.array([[1, -4, 2, -3, 6, 3, -3]])
    ps = [4, 3, 3, 1, 0, 0, 0]; kk = np.array([[1, -4, 2, -3, 6, 3, -3]])
    ms = chiral_mask(sorted(ps), kk[:, [3, 1, 2, 0, 4, 5, 6]] if False else kk)
    # (columns in the order of the skeleton as listed in ps; the mask only needs type and k per column)
    print("   K2a vector-like pair planted into the observed set is rejected by the chirality filter:", not bool(chiral_mask(ps, kk)[0]))
    print("   K2b odd number of doublets rejected by the skeleton filter:", not skeleton_ok([4, 3, 3, 1, 0, 1]) and skeleton_ok([4, 3, 3, 1, 0]))
    obs = np.array([[6, -3, -4, 2, 1]]); bad = np.array([[7, -3, -4, 2, 1]])      # columns in sorted type order: (1,1), (1,2), (3b,1), (3b,1), (3,2)
    k2 = (not bool(chiral_mask(ps, kk)[0])) and (not skeleton_ok([4, 3, 3, 1, 0, 1])) and bool(any((rows == obs).all(1))) and not any((rows == bad).all(1))
    print("   K2c the observed row is a solution of the anomaly equations and the same row with e^c shifted by one is not:", bool(any((rows == obs).all(1))) and not any((rows == bad).all(1)))
    # ---- K4 independent brute force on the observed skeleton ----
    rng = range(-KMAX, KMAX + 1); ks = np.array(list(rng), dtype=np.int64)
    G = np.stack(np.meshgrid(ks, ks, ks, ks, ks[ks != 0], indexing="ij"), -1).reshape(-1, 5)          # Q, ub, db, L, e (sk order is by type below)
    q, ub, db, l, e = (G[:, i] for i in range(5))
    ok = (2 * q + ub + db == 0) & (3 * q + l == 0) & (6 * q + 3 * ub + 3 * db + 2 * l + e == 0) & (6 * q**3 + 3 * ub**3 + 3 * db**3 + 2 * l**3 + e**3 == 0)
    br = G[ok]; br = np.unique(np.sort(br[:, 1:3], 1).tolist() and np.column_stack([br[:, 0], np.sort(br[:, 1:3], 1), br[:, 3], br[:, 4]]), axis=0)
    # enumerator rows are in sorted-type order: types 1 (1,2), 3 (3b,1) twice... map to the same layout
    en = solve_skeleton(sk)                                        # columns sorted by type: [0:(1,1), 1:(1,2), 3:(3b,1), 3, 4:(3,2)]
    en2 = np.column_stack([en[:, 4], en[:, 2], en[:, 3], en[:, 1], en[:, 0]])
    en2 = np.unique(np.column_stack([en2[:, 0], np.sort(en2[:, 1:3], 1), en2[:, 3], en2[:, 4]]), axis=0)
    print(f"   K4 brute force over all ordered 5-tuples gives {len(br)} sets; the enumerator gives {len(en2)}; equal: {np.array_equal(br, en2)}")
    k4 = np.array_equal(br, en2)
    # ---- the enumeration ----
    res = {}
    for n in (3, 4, 5, 6):
        S = gen_sets(n); res[n] = S
        print(f"   n = {n}: {len(S)} primitive chiral sets, up to the sign of y  ({time.time() - t0:.0f} s)")
    k1 = SM in res[5]
    mh = mass_h(SM) if k1 else []
    print(f"   K1 observed generation found at n = 5: {k1}; Yukawa mass for all with h = {mh}; accidental symmetries {accidental(SM, mh[0]) if mh else None}")
    # K3 family
    def ks_of(a):
        yq = F(1, 6) + a / 3; yl = F(-1, 2) - a
        v = [yq, -yq - F(1, 2), F(1, 2) - yq, yl, F(1, 2) - yl, a]; v = [x * 6 for x in v]
        assert all(x.denominator == 1 for x in v); v = [int(x) for x in v]; g = math.gcd(*[abs(x) for x in v]); return [x // g for x in v]
    fam = {}
    for a in (F(1, 2), F(-1, 2), F(1), F(-1)):
        v = ks_of(a); t = [4, 3, 3, 1, 0, 0]                    # Q, u^c, d^c, L, e^c, nu^c  (type order: (3,2), (3b,1), (3b,1), (1,2), (1,1), (1,1))
        S = tuple(sorted(zip(t, v))); S = min(S, tuple(sorted((tt, -kk) for tt, kk in S)))
        fam[a] = (v, S in res[6])
        print(f"   K3 a = {a}: k = {v}  found at n = 6: {S in res[6]}")
    k3 = fam[F(1, 2)][1] and fam[F(1)][1] and not fam[F(-1, 2)][1] and not fam[F(-1)][1]
    ctrl = k1 and k3 and k4 and k2
    print("controls:", "all met" if ctrl else "NOT MET")
    if not ctrl: sys.exit(1)
    # ---- questions ----
    print("\n== questions ==")
    print(f"   {'n':>2} {'sets':>8} {'C.2.2 mass':>11} {'C.2.2 and C.2.3=2':>18} {'C.2.4 SU(5)':>12} {'C.2.2 and SU(5)':>16}")
    detail = {}
    for n in (3, 4, 5, 6):
        S = res[n]; m2 = []; m23 = []; s5 = 0; both = 0
        for s in S:
            hs = mass_h(s)
            u = su5(s)
            s5 += u
            if hs:
                m2.append(s); both += u
                if accidental(s, hs[0]) == 2: m23.append(s)
        detail[n] = (m2, m23)
        print(f"   {n:>2} {len(S):>8} {len(m2):>11} {len(m23):>18} {s5:>12} {both:>16}")
    for n in (3, 4, 5, 6):
        m2, m23 = detail[n]
        if len(m2) <= 12:
            for s in m2: print(f"      n={n} C.2.2: {describe(s)}  h={mass_h(s)} accidental={accidental(s, mass_h(s)[0])}")
        else:
            print(f"      n={n}: {len(m2)} sets with C.2.2; first 12 by size of the largest |k|:")
            for s in sorted(m2, key=lambda s: (max(abs(k) for _, k in s), describe(s)))[:12]: print(f"         {describe(s)}  h={mass_h(s)} accidental={accidental(s, mass_h(s)[0])}")
    allm = [s for n in (5, 6) for s in detail[n][0]]
    # C.2.6
    cnt = {"sm_skeleton": 0, "pattern": 0, "H_neutral": 0, "H_neutral_n_charged": 0}; ex = []
    for n in (5, 6):
        for s_ in detail[n][0]:
            h = mass_h(s_)[0]; c = charges(s_, h)
            if c is None: continue
            cnt["sm_skeleton"] += 1
            if not c: continue
            cnt["pattern"] += 1
            for (sg, qp, qn, qe, qH, qD) in c:
                if qH == 0:
                    cnt["H_neutral"] += 1
                    if qn != 0: cnt["H_neutral_n_charged"] += 1; ex.append((s_, sg, (qp, qn, qe, qH, qD)))
    print()
    print(f"   C.2.6 sets with the Standard Model skeleton and C.2.2: {cnt['sm_skeleton']}; with the Yukawa pattern of the erratum for at least one sign of y: {cnt['pattern']}; (set, sign) pairs with neutral hydrogen: {cnt['H_neutral']}; of which neutron charged: {cnt['H_neutral_n_charged']}")
    for s_, sg, c in ex[:8]: print(f"      {describe(s_)} (sign {sg:+d}): q_p={c[0]} q_n={c[1]} q_e={c[2]} q_H={c[3]} q_D={c[4]}")
    for sg, qp, qn, qe, qH, qD in charges(SM, mass_h(SM)[0]): print(f"      observed set (sign {sg:+d}): q_p={qp} q_n={qn} q_e={qe} q_H={qH} q_D={qD}")
    # post hoc: counts up to the SU(3) outer automorphism (3 <-> 3b) and complete lists for n = 4, 5
    cc = {2: 3, 3: 2, 4: 5, 5: 4, 0: 0, 1: 1}
    def cconj(s_): return min(tuple(sorted((cc[t], k) for t, k in s_)), tuple(sorted((cc[t], -k) for t, k in s_)))
    print()
    print("   post hoc (not gated): counts up to the exchange of 3 and 3b as well")
    for n in (4, 5, 6):
        allc = {min(s_, cconj(s_)) for s_ in res[n]}; m2c = {min(s_, cconj(s_)) for s_ in detail[n][0]}
        print(f"      n={n}: {len(allc)} sets, {len(m2c)} with C.2.2")
    print()
    print("   K5 all n = 4 sets and all n = 5 sets:")
    for n in (4, 5):
        for s_ in sorted(res[n]): print(f"      n={n}: {describe(s_)}  C.2.2 h={mass_h(s_)}")
    print()
    print(f"\n   total time {time.time() - t0:.0f} s")
