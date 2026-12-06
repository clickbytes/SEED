"""Iteration 60: recall and precision of the limit finder against the family corpus."""
from __future__ import annotations

import time
from pathlib import Path

import sympy as sp

from seed import feynman
from seed.corpus import load
from seed.corpus.families import FAMILIES

P = lambda s: sp.sympify(s, locals={n: sp.Symbol(n, positive=True) for n in "abcdEGhkKLmMnpqRrtTuVvbxyzomegatheta".split()} if False else None)


def parse(s):
    names = {str(x) for x in sp.sympify(s).free_symbols}
    return sp.sympify(s, locals={n: sp.Symbol(n, positive=True) for n in names})


fam = [(i, parse(par), v, d, parse(ch), note) for i, par, v, d, ch, note in FAMILIES]
pool = {}                                    # exact formula -> source
for i, par, v, d, ch, note in fam:
    pool.setdefault(sp.srepr(par), f"family parent {i}")
    pool.setdefault(sp.srepr(ch), f"family child {i}")
for e in load():
    pool.setdefault(sp.srepr(sp.sympify(e.rhs)), f"own {e.eid}")
for e in feynman.load() + feynman.load_bonus():
    pool.setdefault(sp.srepr(e["expr"]), f"feynman {e['id']}")


def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 30 else None


found_true, lookup_true, links_all, notes = 0, 0, 0, []
for i, par, v, d, ch, note in fam:
    syms = sorted(par.free_symbols, key=lambda s: s.name)
    target = next(s for s in syms if s.name == v)
    hits = []
    for z in syms:
        for dd in ("oo", "0"):
            r = lim(par, z, dd)
            if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or r == sp.oo or r == -sp.oo:
                continue
            key = sp.srepr(r)
            if key in pool and key != sp.srepr(par):
                hits.append((z.name, dd, pool[key]))
    true_hit = (v, d, f"family child {i}") in hits or any(h[0] == v and h[1] == d for h in hits)
    r_true = lim(par, target, d)
    equal = r_true is not None and sp.simplify(r_true - ch) == 0
    exact = r_true is not None and sp.srepr(r_true) == sp.srepr(ch)
    found_true += exact
    lookup_true += any(h[0] == v and h[1] == d for h in hits)
    links_all += len(hits)
    other = [h for h in hits if not (h[0] == v and h[1] == d)]
    print(f"{i:28s} true limit {'exact match' if exact else ('equal but written differently' if equal else 'NO'):28s} links found {len(hits)}; others: {other[:3]}")
n = len(fam)
print(f"recall by lookup of the limit in the formula pool (the finder as specified): {lookup_true}/{n} = {lookup_true / n:.0%}")
print(f"\nrecall (exact match of the true limit): {found_true}/{n} = {found_true / n:.0%}; all links found {links_all}; precision (true / all) {found_true / links_all:.0%}" if links_all else "no links")
