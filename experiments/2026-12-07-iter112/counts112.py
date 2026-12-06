"""Iteration 112: (A) exact counts of dependency structures, (B) number of equivalent seed choices, (C) shape of the ledger graph vs random."""
import itertools, math, random, sys
from math import comb, factorial
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from seed import ledger

# ---------- A. counts ----------
def dags(nmax):
    a = [1]
    for n in range(1, nmax + 1):
        a.append(sum((-1) ** (k + 1) * comb(n, k) * 2 ** (k * (n - k)) * a[n - k] for k in range(1, n + 1)))
    return a
def sources(nmax):
    """b[n][k] = labelled DAGs on n nodes with exactly k sources."""
    b = {0: {0: 1}}
    for n in range(1, nmax + 1):
        b[n] = {}
        for k in range(1, n + 1):
            m = n - k; tot = 0
            for s2, cnt in b[m].items():
                tot += cnt * (2 ** k - 1) ** s2 * 2 ** (k * (m - s2))
            b[n][k] = comb(n, k) * tot
    return b
def brute(n):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j]
    total = 0; one = 0
    for mask in range(1 << len(pairs)):
        adj = [[] for _ in range(n)]; indeg = [0] * n
        for t, (i, j) in enumerate(pairs):
            if mask >> t & 1: adj[i].append(j); indeg[j] += 1
        deg = indeg[:]; stack = [v for v in range(n) if deg[v] == 0]; seen = 0
        src = len(stack)
        while stack:
            v = stack.pop(); seen += 1
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 0: stack.append(w)
        if seen == n:
            total += 1; one += (src == 1)
    return total, one
NMAX = 60
A = dags(NMAX); B = sources(NMAX)
print("== A. counts ==")
ok = True
for n in range(1, 5):
    t, o = brute(n)
    good = (t == A[n] and o == B[n].get(1, 0)); ok &= good
    print(f"  n={n}: brute force DAGs {t}, formula {A[n]}; one-source brute {o}, formula {B[n].get(1,0)} {'OK' if good else 'MISMATCH'}")
print("  GATE A (brute force n<=4 equals recurrences):", "met" if ok else "NOT MET")
if ok:
    for n in (5, 10, 28, 59):
        one = B[n][1]; tot = A[n]
        print(f"  n={n:2d}: n! = 10^{math.log10(factorial(n)):.1f};  labelled DAGs = 10^{math.log10(tot):.1f};  with exactly one source = 10^{math.log10(one):.1f}  (share {one/tot:.2e})")
    from fractions import Fraction
    n = 28
    # share of DAGs by number of sources, n = 28: how many sources does a typical DAG have
    tot = A[n]; mean_src = sum(k * v for k, v in B[n].items()) / tot
    print(f"  n=28: mean number of sources over all DAGs = {mean_src:.2f}; observed ledger has 28 roots among 53 nodes")

# ---------- B. bases ----------
print("\n== B. number of equivalent seed choices ==")
exp = {"alpha": (1, 0), "m_e": (0, 1), "R_inf": (2, 1), "a_0": (-1, -1), "E_h": (2, 1), "r_e": (1, -1),
       "lambda_C": (0, -1), "mu_B": (0, -1), "epsilon_0": (-1, 0), "mu_0": (1, 0), "g_e": (1, 0)}
names = list(exp); pairs = [(x, y) for x, y in itertools.combinations(names, 2) if exp[x][0] * exp[y][1] - exp[x][1] * exp[y][0] != 0]
print(f"  atomic block: {len(names)} quantities, rank 2; pairs from which all others follow: {len(pairs)} of {comb(len(names),2)}")
# electroweak + Yukawa sector, generic Jacobian
L = ledger.build()
conv = {n.name for n in L if n.status is ledger.Status.CONVENTIONAL}
def sector(names_eq):
    eqs = []
    for nm in names_eq:
        n = L[nm]; vs = [p for p in n.parents if p not in conv] + [nm]
        eqs.append(vs)
    return eqs
ew = ["G_F", "M_Z", "M_W"] + [f"y_{f}" for f in ("e", "mu", "tau", "u", "d", "s", "c", "b", "t")]
eqs = sector(ew)
vars_ = sorted({v for e in eqs for v in e}); idx = {v: i for i, v in enumerate(vars_)}
rng = np.random.default_rng(1)
def count_bases(eqs, vars_, seed, oneway=()):
    rng = np.random.default_rng(seed)
    J = np.zeros((len(eqs), len(vars_)))
    for r, e in enumerate(eqs):
        for v in e: J[r, idx[v]] = rng.normal()
    dets = [abs(np.linalg.det(J[:, T])) for T in itertools.combinations(range(len(vars_)), len(eqs))]
    return dets
def tally(dets, tols=(1e-12, 1e-9, 1e-6, 1e-4)):
    return {t: sum(d > t for d in dets) for t in tols}
c1 = tally(count_bases(eqs, vars_, 1)); c2 = tally(count_bases(eqs, vars_, 2))
print(f"  electroweak + Yukawa sector: {len(vars_)} quantities, {len(eqs)} relations; sets of {len(vars_)-len(eqs)} inputs from which all follow (relations all invertible), by determinant threshold: seed 1 {c1}; seed 2 {c2}")
# one-way reading: M_Z, M_W only determine the child
def count_oneway(eqs, vars_, oneway_children, seeds=(3, 4, 5)):
    res = []
    for sd in seeds:
        rng = np.random.default_rng(sd)
        J = np.zeros((len(eqs), len(vars_)))
        for r, e in enumerate(eqs):
            for v in e: J[r, idx[v]] = rng.normal()
        dets = []
        for T in itertools.combinations(range(len(vars_)), len(eqs)):
            if any(e[-1] in oneway_children and idx[e[-1]] not in T for e in eqs): continue
            dets.append(abs(np.linalg.det(J[:, T])))
        res.append(tally(dets))
    return res
print("  same sector with M_Z and M_W one-way (computed from their parents, never an input):", count_oneway(eqs, vars_, {"M_Z", "M_W"}))

# ---------- C. shape of the observed graph ----------
print("\n== C. shape of the ledger graph vs random graphs with the same in-degrees ==")
DYN = {"M_Z", "M_W", "g_e", "m_p", "m_n"}
def build_graph(relations_only, dynamical=False):
    nodes = [n for n in L if n.status is not ledger.Status.CONVENTIONAL]
    par = {}
    for n in nodes:
        ps = tuple(p for p in n.parents if p not in conv)
        if relations_only and n.link in (ledger.Link.DEFINITION, ledger.Link.RELABELLING): ps = ()
        if dynamical and n.name not in DYN: ps = ()
        if ps: par[n.name] = ps
    allnames = [n.name for n in nodes]
    if relations_only or dynamical:
        drop = {n.name for n in nodes if (n.link in (ledger.Link.DEFINITION, ledger.Link.RELABELLING)) or (dynamical and n.parents and n.name not in DYN)}
        allnames = [x for x in allnames if x not in drop]
    return allnames, par
def stats(allnames, par):
    out = {x: 0 for x in allnames}
    for ch, ps in par.items():
        for p in ps: out[p] += 1
    # longest chain
    memo = {}
    def depth(x):
        if x in memo: return memo[x]
        memo[x] = 0 if x not in par else 1 + max(depth(p) for p in par[x]); return memo[x]
    longest = max(depth(x) for x in allnames)
    roots = [x for x in allnames if x not in par]
    dang = sum(out[x] == 0 for x in roots)
    edges = sum(out.values()); top5 = sum(sorted(out.values(), reverse=True)[:5]) / edges
    return dict(longest=longest, maxout=max(out.values()), dangling=dang, top5=top5, edges=edges, roots=len(roots))
def acyclic(par):
    state = {}
    def visit(x):
        if state.get(x) == 1: return False
        if state.get(x) == 2: return True
        state[x] = 1
        for p in par.get(x, ()):
            if not visit(p): return False
        state[x] = 2; return True
    return all(visit(x) for x in list(par))
rng = random.Random(20261207)
for label, rel, dyn, roots_only in (("all edges (as in the ledger), registered null (parents from any node)", False, False, False),
                                    ("relations only, registered null", True, False, False),
                                    ("[added after seeing the first run] all edges, parents drawn from inputs only", False, False, True),
                                    ("[added after seeing the first run] relations only, parents from inputs only", True, False, True),
                                    ("[added after seeing the first run] dynamical relations only (M_Z, M_W, g_e, m_p, m_n), parents from inputs only", False, True, True)):
    allnames, par = build_graph(rel, dyn)
    inputs = [x for x in allnames if x not in par]
    lg = sum(math.log10(comb(len((inputs if roots_only else allnames)) - (0 if roots_only else 1), len(ps))) for ps in par.values())
    print(f"  size of the space of random graphs with these in-degrees: 10^{lg:.1f}")
    obs = stats(allnames, par)
    print(f"  {label}: {len(allnames)} nodes, {len(par)} derived, observed {obs}")
    res = {k: [] for k in ("longest", "maxout", "dangling", "top5")}
    tries = 0
    while len(res["longest"]) < 10000:
        tries += 1
        p2 = {}
        for ch, ps in par.items():
            pool = [x for x in (inputs if roots_only else allnames) if x != ch]
            p2[ch] = tuple(rng.sample(pool, len(ps)))
        if not acyclic(p2): continue
        s = stats(allnames, p2)
        for k in res: res[k].append(s[k])
    print(f"    accepted {len(res['longest'])} of {tries} random graphs")
    for k in res:
        v = sorted(res[k]); m = sum(v) / len(v)
        p_hi = sum(x >= obs[k] for x in v) / len(v); p_lo = sum(x <= obs[k] for x in v) / len(v)
        print(f"    {k:9s} observed {obs[k]:.3f}  null mean {m:.3f}  [2.5%, 97.5%] = [{v[250]:.3f}, {v[9750]:.3f}]  P(null >= obs) = {p_hi:.4f}  P(null <= obs) = {p_lo:.4f}")
