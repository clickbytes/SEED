"""Iteration 122: the replication battery (docs/iterations/iter-122.md, sections 5 and 9).

One script, one part per run, so that the parts can run in parallel:

    python -I experiments/2026-12-07-iter122/battery122.py g0-exchange     # G0: the instrument on the Feynman set
    python -I experiments/2026-12-07-iter122/battery122.py g0-dict
    python -I experiments/2026-12-07-iter122/battery122.py g0-links
    python -I experiments/2026-12-07-iter122/battery122.py g0-power
    python -I experiments/2026-12-07-iter122/battery122.py q-t1 | q-t2 | q-t3 | q-t4 | q-t5 | q-t6   # the QUDT list

The functions are copied from the scripts of iterations 54 (shape dictionary), 61 (limit links), 91 (power law) and 99
(exchange symmetry, scaling beyond units). The only change is that the table of dimensions is passed per equation,
because a QUDT symbol such as m or n means different things in different equations. The QUDT parts check the hashes of
the frozen list first and stop if they differ.
"""
from __future__ import annotations

import csv
import hashlib
import os
import random
import re
import sys
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

warnings.filterwarnings("ignore")
np.seterr(all="ignore")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from seed import feynman, qudt  # noqa: E402

SEED = 20261302                    # seed of the QUDT parts, fixed in section 9 of the plan
WORKERS = max(1, min(6, (os.cpu_count() or 4) // 2))
FROZEN_L = "5d70013e488b627a19c32efc3b41f8383db2112120a3ee134616cf52f2b7e14e"
FROZEN_H = "be2f67b8b979ddc647e4c6bdac38b8cd290f042e9c3b76ab3680a1fa02444d76"

_ns: dict = {}
exec(compile((ROOT / "experiments/2026-12-06-iter54/iter54.py").read_text(encoding="utf-8").split("eq100 = ")[0], "iter54-head", "exec"), _ns)
tree, nodes, walk, learn, apply, shuffle_ops = (_ns[k] for k in ("tree", "nodes", "walk", "learn", "apply", "shuffle_ops"))


# ---- iteration 99: exchange symmetry and scaling beyond units, with the table per equation -----------------------------

def groups(ex, tab):
    g = {}
    for s in ex.free_symbols:
        g.setdefault(tuple(tab[s.name]), []).append(s.name)
    return g


def numeq(a, b, rng):
    fs = sorted(a.free_symbols | b.free_symbols, key=lambda s: s.name)
    for _ in range(3):
        sub = {s: float(rng.uniform(1.1, 1.9)) for s in fs}
        try:
            x = complex(a.xreplace(sub).evalf())
            y = complex(b.xreplace(sub).evalf())
        except Exception:
            return False
        if abs(x - y) > 1e-8 * (1 + abs(x)):
            return False
    return True


def has_sym(ex, tab, rng):
    syms = {s.name: s for s in ex.free_symbols}
    for names in groups(ex, tab).values():
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                sw = ex.xreplace({syms[a]: syms[b], syms[b]: syms[a]})
                if sw == ex or numeq(sw, ex, rng):
                    return True
    return False


def shuffled_dim(ex, tab, rng):
    g = groups(ex, tab)
    syms = {s.name: s for s in ex.free_symbols}
    bydim = {d: [syms[n] for n in names] for d, names in g.items()}

    def rec(t):
        if t.is_Symbol:
            for ss in bydim.values():
                if t in ss:
                    return ss[rng.integers(len(ss))]
            return t
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)


def extra(ex, tab, rng):
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    n = len(syms)
    if n == 0 or ex.has(sp.zoo) or ex.has(sp.nan):
        return None
    M = np.array([[float(x) for x in tab[s.name]] for s in syms])
    r = np.linalg.matrix_rank(M)
    try:
        f = sp.lambdify(syms, ex, "numpy")
        gs = [sp.lambdify(syms, sp.diff(ex, s) * s, "numpy") for s in syms]
    except Exception:
        return None
    A = []
    for _ in range(40):
        pt = rng.uniform(0.3, 1.2, n)
        try:
            fv = complex(f(*pt))
            gv = [complex(g(*pt)) for g in gs]
        except Exception:
            continue
        if not all(np.isfinite([fv] + gv)) or any(abs(z.imag) > 1e-9 for z in gv + [fv]):
            continue
        A.append([z.real for z in gv] + [-fv.real])
    if len(A) < n + 3:
        return None
    A = np.array(A)
    A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-300)
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * sv[0])) + max(0, (n + 1) - len(sv)) - r


def _exchange_draw(args):
    forms, seed = args
    rng = np.random.default_rng(seed)
    return sum(has_sym(shuffled_dim(ex, tab, rng), tab, rng) for _, ex, tab in forms)


def _extra_draw(args):
    forms, seed = args
    rng = np.random.default_rng(seed)
    c = 0
    for _, ex, tab in forms:
        x = extra(shuffled_dim(ex, tab, rng), tab, rng)
        c += x is not None and x >= 1
    return c


# ---- iteration 61: exact limit links ---------------------------------------------------------------------------------

def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 20 else None


def links(exprs, ids):
    pool = {}
    for i, ex in zip(ids, exprs):
        pool.setdefault(sp.srepr(ex), []).append(i)
    out = []
    for i, ex in zip(ids, exprs):
        for z in sorted(ex.free_symbols, key=lambda s: s.name):
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or not r.free_symbols:
                    continue
                hit = [a for a in pool.get(sp.srepr(r), []) if a != i]
                if hit:
                    out.append((i, z.name, d, hit[0], str(r)[:60]))
    return out


def _links_count(args):
    exprs, ids = args
    return len(links(exprs, ids))


def relabelled(exprs, rng):
    use = Counter(s.name for ex in exprs for s in ex.free_symbols)
    names = sorted(use)
    w = np.array([use[n] for n in names], dtype=float)
    out = []
    for ex in exprs:
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        pick = rng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
        out.append(ex.xreplace({s: sp.Symbol(names[k], positive=True) for s, k in zip(syms, pick)}))
    return out


# ---- iteration 91: pure power law in some variable --------------------------------------------------------------------

def powerlaw(ex, rng):
    fs = sorted(ex.free_symbols, key=lambda s: s.name)
    for x in fs:
        ks = []
        for _ in range(3):
            base = {s: float(rng.uniform(0.3, 0.9)) for s in fs}
            try:
                f0 = complex(ex.xreplace(base).evalf())
                rr = []
                for lam in (2.0, 3.0, 5.0):
                    s2 = dict(base)
                    s2[x] = base[x] * lam
                    q = complex(ex.xreplace(s2).evalf()) / f0
                    if abs(q.imag) > 1e-9 or q.real <= 0 or not np.isfinite(q.real):
                        raise ValueError
                    rr.append(np.log(q.real) / np.log(lam))
            except Exception:
                ks = None
                break
            if max(rr) - min(rr) > 1e-6:
                ks = None
                break
            ks.append(rr[0])
        if ks and max(ks) - min(ks) < 1e-6 and abs(ks[0]) > 1e-6:
            return True
    return False


def shuffled_leaf(ex, rng):
    ss = sorted(ex.free_symbols, key=lambda s: s.name)

    def rec(t):
        if t.is_Symbol:
            return ss[rng.integers(len(ss))]
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)


def _power_draw(args):
    exprs, seed = args
    rng = np.random.default_rng(seed)
    c = 0
    for ex in exprs:
        e2 = shuffled_leaf(ex, rng)
        if e2.free_symbols and not (e2.has(sp.zoo) or e2.has(sp.nan)):
            c += powerlaw(e2, rng)
    return c


def _power_dim_draw(args):
    forms, seed = args                                  # forms: (id, expr, table)
    rng = np.random.default_rng(seed)
    c = 0
    for _, ex, tab in forms:
        e2 = shuffled_dim(ex, tab, rng)
        if e2.free_symbols and not (e2.has(sp.zoo) or e2.has(sp.nan)):
            c += powerlaw(e2, rng)
    return c


# ---- helpers ---------------------------------------------------------------------------------------------------------

def pmap(fn, args):
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        return list(ex.map(fn, args))


def describe(real, null, label):
    null = np.array(null, dtype=float)
    hi = np.percentile(null, 97.5)
    p = float(np.mean(null >= real))
    print(f"   {label}: real {real}; null mean {null.mean():.1f}, 95% [{np.percentile(null, 2.5):.0f}, {hi:.0f}]; share of null draws at or above the real value {p:.2f}; above the 97.5th percentile: {real > hi}")
    return real > hi


def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"   G0 {name}: got {got}, earlier {want}, tolerance {tol}: {'PASS' if ok else 'FAIL'}")
    return ok


def feynman_forms():
    """The corpus of iteration 99: Feynman and bonus formulas that are homogeneous under the authors' units."""
    rows = list(csv.reader(open(ROOT / "data/feynman-units/units.csv", encoding="utf-8-sig")))
    U = {}
    for r in rows[1:]:
        if len(r) >= 7 and r[0]:
            m, s, kg, K, V = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
            U[r[0]] = (kg + V, m + 2 * V, s - 3 * V, -V, K, Fraction(0))

    def parse(f):
        ids = set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", f)) - {"sin", "cos", "tan", "exp", "log", "sqrt", "arccos", "arcsin", "ln", "pi"}
        return sp.sympify(f, locals={n: sp.Symbol(n, positive=True) for n in ids})

    def hom(ex):
        if any(s.name not in U for s in ex.free_symbols):
            return False
        try:
            feynman.dim_of(ex, {s.name: tuple(sp.Rational(x.numerator, x.denominator) for x in U[s.name]) for s in ex.free_symbols})
            return True
        except Exception:
            return False

    feyn = [(e["id"], e["expr"]) for e in feynman.load()]
    bon = list(csv.DictReader(open(ROOT / "data/feynman-units/BonusEquations.csv", encoding="utf-8-sig")))
    bonus = [(r["Filename"] + ":" + r["Name"][:18], parse(r["Formula"])) for r in bon if r["Formula"].strip()]
    return [(i, ex, {s.name: U[s.name] for s in ex.free_symbols}) for i, ex in feyn + bonus if hom(ex)]


def qudt_lists():
    records = qudt.build()
    parsed = [r for r in records if r.status == "parsed"]
    hom = [r for r in parsed if r.dimensioned and r.homogeneous]
    sha = lambda lines: hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
    if sha(sorted(r.kind for r in parsed)) != FROZEN_L or sha(sorted(r.kind for r in hom)) != FROZEN_H:
        sys.exit("the list differs from the frozen list (section 9 of the plan); nothing is run")
    return parsed, hom


# ---- G0: the instrument on the Feynman set ---------------------------------------------------------------------------

def g0_exchange():
    print("G0 exchange symmetry and scaling beyond units (iteration 99)")
    forms = feynman_forms()
    rng = np.random.default_rng(20261299)
    print(f"   corpus: {len(forms)} formulas homogeneous under the authors' units (earlier 117)")
    elig = [f for f in forms if any(len(v) >= 2 for v in groups(f[1], f[2]).values())]
    real = sum(has_sym(ex, tab, rng) for _, ex, tab in elig)
    null = pmap(_exchange_draw, [(elig, 20261299 + k) for k in range(100)])
    ok = [check("exchange symmetry real", real, 23, 0), check("eligible", len(elig), 57, 0)]
    describe(real, null, "exchange symmetry")
    ok.append(check("exchange null mean", float(np.mean(null)), 9.9, 1.5))
    ex_real = [extra(ex, tab, rng) for _, ex, tab in forms]
    ex_real = [x for x in ex_real if x is not None]
    nreal = sum(1 for x in ex_real if x >= 1)
    nn = pmap(_extra_draw, [(forms, 20261299 + 1000 + k) for k in range(100)])
    ok.append(check("scaling beyond units real", nreal, 39, 1))
    ok.append(check("scaling formulas counted", len(ex_real), 117, 1))      # the plan says "39 of 117 within one"; which formula returns no result depends on the random sample points
    describe(nreal, nn, "scaling beyond units")
    ok.append(check("scaling null mean", float(np.mean(nn)), 30.5, 3))
    print("G0 exchange part:", "PASS" if all(ok) else "FAIL")


def g0_dict():
    print("G0 shape-level dictionary (iteration 54)")
    eq100 = [tree(e["expr"]) for e in feynman.load()]
    eq20 = [tree(e["expr"]) for e in feynman.load_bonus()]
    rng = random.Random(20261254)
    ent, cur = learn(eq100)
    total = sum(nodes(t) for t in eq100)
    saved = total - sum(nodes(t) for t in cur) - sum(n for _, _, n, _ in ent)
    ok = [check("total nodes", total, 1257, 0), check("nodes saved within the corpus", saved, 261, 0)]
    null = []
    for _ in range(100):
        e2, c2 = learn(shuffle_ops(eq100, rng))
        null.append(total - sum(nodes(t) for t in c2) - sum(n for _, _, n, _ in e2))
    describe(saved, null, "within-corpus saving")
    ok.append(check("within-corpus null mean", float(np.mean(null)), 107, 15))
    real_tr = apply(list(eq20), ent)
    nt = [apply(shuffle_ops(eq20, rng), ent) for _ in range(100)]
    ok.append(check("transfer to the 20 bonus formulas (nodes saved)", real_tr, 24, 0))
    describe(real_tr, nt, "transfer to the 20")
    ok.append(check("transfer null mean", float(np.mean(nt)), 1.8, 1.5))
    print("G0 dictionary part:", "PASS" if all(ok) else "FAIL")


def g0_links():
    print("G0 exact limit links (iteration 61)")
    eqs = feynman.load() + feynman.load_bonus()
    ids = [e["id"] for e in eqs]
    exprs = [e["expr"] for e in eqs]
    use = Counter(n for e in eqs for n in e["variables"])
    names = sorted(use)
    w = np.array([use[n] for n in names], dtype=float)
    rng = np.random.default_rng(20261261)
    copies = []
    for _ in range(15):
        ex2 = []
        for ex in exprs:
            syms = sorted(ex.free_symbols, key=lambda s: s.name)
            pick = rng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
            ex2.append(ex.xreplace({s: sp.Symbol(names[k], positive=True) for s, k in zip(syms, pick)}))
        copies.append((ex2, ids))
    null = pmap(_links_count, copies)
    print(f"   null (15 relabelled copies, computed first): {null}; maximum {max(null)}")
    real = links(exprs, ids)
    for l in real:
        print("     ", l)
    ok = [check("links among the 120", len(real), 4, 0), check("null maximum", max(null), 0, 0)]
    print("G0 links part:", "PASS" if all(ok) else "FAIL")


def g0_power():
    print("G0 power law in some variable (the function of iteration 91 on the 120 Feynman and bonus formulas)")
    eqs = feynman.load() + feynman.load_bonus()
    exprs = [e["expr"] for e in eqs]
    forms = [(e["id"], e["expr"], {n: tuple(feynman.dim(w)) for n, w in feynman.ASSIGN[e["id"]].items()}) for e in eqs]
    rng = np.random.default_rng(20261291)
    real = sum(powerlaw(ex, rng) for ex in exprs)
    ok = [check("power laws", real, 92, 2)]
    print("   null of iterations 66 to 68 (occurrence-level shuffle within the dimension class, the null the first result was measured against)")
    nd = pmap(_power_dim_draw, [(forms, 20261291 + k) for k in range(100)])
    describe(real, nd, "power law, dimension-class null")
    ok.append(check("dimension-class null mean", float(np.mean(nd)), 85, 3))
    print("   null of iteration 91 (any leaf replaced by any symbol of the formula; the null T4 uses on QUDT); no earlier value on this set, reported as the baseline")
    nl = pmap(_power_draw, [(exprs, 20261291 + 500 + k) for k in range(100)])
    describe(real, nl, "power law, leaf null")
    print("G0 power-law part:", "PASS" if all(ok) else "FAIL")


# ---- the QUDT list ---------------------------------------------------------------------------------------------------

def q_t1():
    parsed, hom = qudt_lists()
    print(f"T1 exchange symmetry (F007): list H has {len(hom)} equations; frozen decision: NOT GATED (12 eligible, power 0.78): can neither pass nor fail")
    forms = [(r.kind, r.rhs, r.table) for r in hom]
    elig = [f for f in forms if any(len(v) >= 2 for v in groups(f[1], f[2]).values())]
    rng = np.random.default_rng(SEED)
    real = sum(has_sym(ex, tab, rng) for _, ex, tab in elig)
    null = pmap(_exchange_draw, [(elig, SEED + k) for k in range(100)])
    print(f"   eligible: {len(elig)}")
    describe(real, null, "exchange symmetry")
    print("   reading: not gated; reported with its power, neither passes nor fails")


def q_t2():
    parsed, _ = qudt_lists()
    print(f"T2 shape-level transfer (F005): {len(parsed)} QUDT trees; frozen decision: GATED (803 nodes, power 1.00)")
    eq100 = [tree(e["expr"]) for e in feynman.load()]
    ent, _ = learn(eq100)
    trees = [tree(r.rhs) for r in parsed]
    total = sum(nodes(t) for t in trees)
    rng = random.Random(SEED)
    real = apply(list(trees), ent)
    null = [apply(shuffle_ops(trees, rng), ent) for _ in range(100)]
    print(f"   dictionary of {len(ent)} entries learned on the 100 Feynman formulas; QUDT nodes {total}")
    passed = describe(real, null, "transfer, nodes saved")
    print(f"   GATED RESULT: {'PASS' if passed else 'FAIL'} (real above the 97.5th percentile of 100 operator shuffles)")
    hits = Counter()
    for t in trees:
        for k, (s, c, n, g) in enumerate(sorted(ent, key=lambda e: -e[2])):
            hits[k] += sum(1 for x in walk(t) if x == s)
    print("   entries that occur in QUDT trees (occurrences, nodes, shape):")
    show = _ns["show"] if "show" in _ns else None
    for k, (s, c, n, g) in enumerate(sorted(ent, key=lambda e: -e[2])):
        if hits[k]:
            print(f"      x{hits[k]}, {n} nodes: {show(s) if show else s}")
    print("SECONDARY (not gated, labelled so):")
    uniq = list({repr(t): t for t in trees}.values())
    ru = apply(list(uniq), ent)
    nu = [apply(shuffle_ops(uniq, rng), ent) for _ in range(100)]
    print(f"   template-deduplicated ({len(uniq)} distinct trees, {sum(nodes(t) for t in uniq)} nodes)")
    describe(ru, nu, "transfer on distinct trees")
    ent2, cur2 = learn(trees)
    saved = total - sum(nodes(t) for t in cur2) - sum(n for _, _, n, _ in ent2)
    nw = []
    for _ in range(100):
        e3, c3 = learn(shuffle_ops(trees, rng))
        nw.append(total - sum(nodes(t) for t in c3) - sum(n for _, _, n, _ in e3))
    print(f"   within-corpus saving on the QUDT trees ({len(ent2)} entries; the first source gave 261 of 1,257 nodes against a null near 107)")
    describe(saved, nw, "within-corpus saving")
    rev = apply(list(eq100), ent2)
    nr = [apply(shuffle_ops(eq100, rng), ent2) for _ in range(100)]
    print("   reverse direction: dictionary learned on QUDT, applied to the 100 Feynman trees")
    describe(rev, nr, "reverse transfer")


def q_t3():
    parsed, _ = qudt_lists()
    ids = [r.kind for r in parsed]
    exprs = [r.rhs for r in parsed]
    print(f"T3 exact limit links (F006): {len(parsed)} formulas; frozen decision: GATED if the null maximum is 2 or less")
    rng = np.random.default_rng(SEED)
    copies = [(relabelled(exprs, rng), ids) for _ in range(15)]
    null = pmap(_links_count, copies)
    nmax = max(null)
    print(f"   null (15 relabelled copies, computed first): {null}; maximum {nmax}; gated: {nmax <= 2}")
    real = links(exprs, ids)
    pairs = {tuple(sorted((a, b))) for a, _, _, b, _ in real}
    print(f"   real links: {len(real)} in {len(pairs)} distinct pairs of formulas")
    for l in real:
        print("     ", l)
    if nmax <= 2:
        print(f"   GATED RESULT: {'PASS' if len(real) > nmax else 'FAIL'} (real {len(real)} against null maximum {nmax})")
    else:
        print("   not gated: can neither pass nor fail")


def q_t4():
    parsed, _ = qudt_lists()
    exprs = [r.rhs for r in parsed]
    print(f"T4 power law in some variable (F007): {len(exprs)} formulas; frozen decision: NOT GATED (power 0.64): can neither pass nor fail")
    rng = np.random.default_rng(SEED)
    real = sum(powerlaw(ex, rng) for ex in exprs)
    null = pmap(_power_draw, [(exprs, SEED + k) for k in range(100)])
    describe(real, null, "power law, leaf null (the null fixed in the plan)")
    print("   reading: not gated; reported with its power, neither passes nor fails")
    _, hom = qudt_lists()
    forms = [(r.kind, r.rhs, r.table) for r in hom]
    rd = sum(powerlaw(ex, rng) for _, ex, _ in forms)
    nd = pmap(_power_dim_draw, [(forms, SEED + 500 + k) for k in range(100)])
    print("SECONDARY (not gated, labelled so): list H only, with the dimension-class null of iterations 66 to 68")
    describe(rd, nd, "power law on H, dimension-class null")


def q_t5():
    _, hom = qudt_lists()
    forms = [(r.kind, r.rhs, r.table) for r in hom]
    print(f"T5 scaling beyond units (F007): {len(forms)} equations; frozen decision: NOT GATED (power 0.69): can neither pass nor fail")
    rng = np.random.default_rng(SEED)
    xs = [extra(ex, tab, rng) for _, ex, tab in forms]
    xs = [x for x in xs if x is not None]
    real = sum(1 for x in xs if x >= 1)
    null = pmap(_extra_draw, [(forms, SEED + 1000 + k) for k in range(100)])
    print(f"   formulas with a result: {len(xs)}")
    describe(real, null, "scaling beyond units")
    print("   reading: not gated; reported with its power, neither passes nor fails")


def q_t6():
    parsed, _ = qudt_lists()
    n = sum(1 for r in parsed for t in sp.preorder_traversal(r.rhs) if t.is_Mul and t.has(sp.pi))
    print(f"T6 pi census (F008): {n} pi nodes against 38 needed: not run")


PARTS = {"g0-exchange": g0_exchange, "g0-dict": g0_dict, "g0-links": g0_links, "g0-power": g0_power,
         "q-t1": q_t1, "q-t2": q_t2, "q-t3": q_t3, "q-t4": q_t4, "q-t5": q_t5, "q-t6": q_t6}

if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else ""
    if part not in PARTS:
        sys.exit("part must be one of: " + ", ".join(PARTS))
    t0 = time.time()
    PARTS[part]()
    print(f"   ({time.time() - t0:.0f} s)")
