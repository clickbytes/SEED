"""Iteration 59: limit-parent links in the repository's own corpus (families of laws present)."""
from __future__ import annotations

import random
import time
from pathlib import Path

import sympy as sp

from seed.corpus import load

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter54" / "iter54.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("eq100 = ")[0], "iter54-head", "exec"), ns)
tree, nodes, show = ns["tree"], ns["nodes"], ns["show"]

cp = load()
consts = {s.name for s in cp.registry if s.value is not None}
items = [(e.eid, sp.sympify(e.rhs)) for e in cp]
shapes = {}
for eid, ex in items:
    shapes.setdefault(repr(tree(ex)), []).append(eid)


def trivial(ex):
    return ex.is_number or ex in (sp.oo, -sp.oo, sp.zoo, sp.nan) or ex.has(sp.zoo) or ex.has(sp.nan) or not ex.free_symbols


def lim(ex, z, direction):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if direction == "oo" else 0, "+")
    except Exception:
        return "fail"
    return r if time.time() - t0 < 20 else "fail"


def links(select, rng=None, min_nodes=5):
    found, fails, tried = [], 0, 0
    for eid, ex in items:
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        cs = [s for s in syms if s.name in consts]
        others = [s for s in syms if s.name not in consts]
        cand = cs if select == "const" else ([rng.choice(others) for _ in cs] if others else [])
        for z in cand:
            for d in ("oo", "0"):
                tried += 1
                r = lim(ex, z, d)
                if r == "fail":
                    fails += 1; continue
                if trivial(r) or nodes(tree(r)) < min_nodes:
                    continue
                hit = [a for a in shapes.get(repr(tree(r)), []) if a != eid]
                if hit:
                    found.append((eid, z.name, d, hit[0], show(tree(r))))
    return found, fails, tried


for mn in (5, 3):
    real, fails, tried = links("const", min_nodes=mn)
    rng = random.Random(20261259 + mn)
    null = [len(links("random", rng, min_nodes=mn)[0]) for _ in range(10)]
    print(f"reading with at least {mn} nodes: limits of constants {tried} tried, {fails} failed, {len(real)} links; random variables {null} (mean {sum(null) / len(null):.1f}); real above max: {len(real) > max(null)}")
    if mn == 3:
        for b, z, d, a, sh in real:
            print(f"   {b}: {z} -> {d} gives the shape of {a}: {sh[:60]}")

print("\nreading (c), added after (a) and (b) (post hoc, stricter): the limit equals another formula's right-hand side exactly, variable names included")
exact = {}
for eid, ex in items:
    exact.setdefault(sp.srepr(ex), []).append(eid)


def exact_links(select, rng=None):
    found = []
    for eid, ex in items:
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        cs = [s for s in syms if s.name in consts]
        others = [s for s in syms if s.name not in consts]
        cand = cs if select == "const" else ([rng.choice(others) for _ in cs] if others else [])
        for z in cand:
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r == "fail" or trivial(r) or nodes(tree(r)) < 3:
                    continue
                hit = [a for a in exact.get(sp.srepr(r), []) if a != eid]
                if hit:
                    found.append((eid, z.name, d, hit[0], str(r)[:50]))
    return found


real = exact_links("const")
rng = random.Random(20261299)
null = [len(exact_links("random", rng)) for _ in range(10)]
print(f"exact-match links from constants: {len(real)}; random variables {null} (mean {sum(null) / len(null):.1f}); real above max: {len(real) > max(null)}")
for b, z, d, a, sh in real:
    print(f"   {b}: {z} -> {d} equals {a}: {sh}")
