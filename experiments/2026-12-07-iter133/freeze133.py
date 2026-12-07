"""Iteration 133, freeze: the nulls and the power of T2 and T3, computed before the real statistic of the new corpora.

Run: python freeze133.py [workers]. Writes nulls133.npz and prints their sha256; battery133.py reads them.
"""
from __future__ import annotations

import hashlib
import math
import random
import sys
import time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "2026-12-06-iter61"))
import prep133 as prep  # noqa: E402
from seed import feynman  # noqa: E402
import shape133 as sh  # noqa: E402

SEED = 2026133
NULL = 1000   # T2 draws
NULL3 = 300   # T3 draws (amended plan)
LOAD = {n: prep.load(n)[0] for n in ("Wiki", "Inflation")}
FEYN = [e["expr"] for e in feynman.load()]
ENT, _ = sh.learn([sh.tree(e) for e in FEYN])


def trees(name):
    return [sh.tree(ex) for _, ex in LOAD[name]]


def t2_draw(arg):
    name, ss = arg
    rng = random.Random(int(ss.generate_state(1)[0]))
    t = trees(name) if name != "pooled" else trees("Wiki") + trees("Inflation")
    return sh.apply(sh.shuffle_ops(t, rng), ENT)


# ---- limit links (iteration 61, unchanged)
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


POOLED = LOAD["Wiki"] + LOAD["Inflation"]
USE = Counter(str(s) for _, ex in POOLED for s in ex.free_symbols)
NAMES = sorted(USE); W = np.array([USE[n] for n in NAMES], dtype=float)


def t3_draw(ss):
    rng = np.random.default_rng(ss)
    ex2 = []
    for _, ex in POOLED:
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        pick = rng.choice(len(NAMES), size=len(syms), replace=False, p=W / W.sum())
        ex2.append(ex.xreplace({s: sp.Symbol(NAMES[k], positive=True) for s, k in zip(syms, pick)}))
    return len(links(ex2, [i for i, _ in POOLED]))


def poisson_sf(k, mu):
    """P(X > k) for X ~ Poisson(mu)."""
    return 1.0 - sum(math.exp(-mu) * mu ** i / math.factorial(i) for i in range(int(k) + 1))


if __name__ == "__main__":
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    t0 = time.time()
    print(f"corpora: Wiki {len(LOAD['Wiki'])} formulas, Inflation {len(LOAD['Inflation'])}; dictionary from the 100 Feynman formulas: {len(ENT)} entries")
    out = {}
    base = np.random.SeedSequence(SEED)
    with Pool(workers) as p:
        print("T2 nulls...", flush=True)
        for k, name in enumerate(("Wiki", "Inflation", "pooled")):
            out["t2_" + name] = np.array(p.map(t2_draw, [(name, s) for s in base.spawn(3)[k].spawn(NULL)], chunksize=20))
        print("T3 null (slow)...", flush=True)
        out["t3"] = np.array(p.map(t3_draw, base.spawn(4)[3].spawn(NULL3), chunksize=2))
    np.savez(HERE / "nulls133.npz", **out)
    sha = hashlib.sha256((HERE / "nulls133.npz").read_bytes()).hexdigest()
    print(f"nulls written; sha256 {sha}; time {time.time() - t0:.0f} s")
    nodes = {n: sum(sh.nodes(t) for t in trees(n)) for n in ("Wiki", "Inflation")}
    nodes["pooled"] = nodes["Wiki"] + nodes["Inflation"]
    print("\nT2 shape-level transfer (nodes saved by the Feynman dictionary)")
    print("corpus      nodes  null mean  null 99th  power at 4.9% of nodes  power at half")
    for name in ("Wiki", "Inflation", "pooled"):
        v = out["t2_" + name]; thr = np.percentile(v, 99)
        pw = lambda frac: poisson_sf(thr, frac * nodes[name])
        print(f"{name:10s} {nodes[name]:6d}  {v.mean():8.2f}  {thr:8.1f}  {pw(24 / 488):20.2f}  {pw(24 / 976):12.2f}")
    v = out["t3"]; mx = int(v.max())
    print(f"\nT3 limit links: null (300 relabellings of the pooled corpus, {len(POOLED)} formulas): distribution {dict(sorted(Counter(v.tolist()).items()))}; maximum {mx}")
    mu = 4 / 120 * len(POOLED)
    print(f"expected links at the Feynman rate (4 per 120 formulas): {mu:.2f}; power of 'more links than the null maximum {mx}': {poisson_sf(mx, mu):.2f}; at half the rate: {poisson_sf(mx, mu / 2):.2f}")
    print("\nDecision rule: gated if power at the first source's effect is at least 0.80")
