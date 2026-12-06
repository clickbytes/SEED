"""Iteration 58: limit-parent links between formulas (limits of constants versus limits of random variables)."""
from __future__ import annotations

import random
import signal
import time
from pathlib import Path

import sympy as sp

from seed import feynman

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter54" / "iter54.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("eq100 = ")[0], "iter54-head", "exec"), ns)
tree, nodes, show = ns["tree"], ns["nodes"], ns["show"]

CONSTS = {"c", "h", "hbar", "kb", "epsilon", "G"}
eqs = feynman.load() + feynman.load_bonus()
shapes = {}
for e in eqs:
    shapes.setdefault(repr(tree(e["expr"])), []).append(e["id"])


def trivial(ex):
    return ex.is_number or ex in (sp.oo, -sp.oo, sp.zoo, sp.nan) or ex.has(sp.zoo) or ex.has(sp.nan) or not ex.free_symbols


def lim(ex, z, direction):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if direction == "oo" else 0, "+")
    except Exception:
        return "fail"
    return r if time.time() - t0 < 30 else "fail"


def links(select, rng=None, reps=1, min_nodes=5):
    found, fails, tried = [], 0, 0
    for e in eqs:
        ex = e["expr"]
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        cs = [s for s in syms if s.name in CONSTS]
        others = [s for s in syms if s.name not in CONSTS]
        cand = cs if select == "const" else ([rng.choice(others)] if others and cs else [])
        if select == "random" and cs:
            cand = [rng.choice(others) for _ in cs] if others else []
        for z in cand:
            for d in ("oo", "0"):
                tried += 1
                r = lim(ex, z, d)
                if r == "fail":
                    fails += 1; continue
                if trivial(r) or nodes(tree(r)) < min_nodes:
                    continue
                key = repr(tree(r))
                hit = [a for a in shapes.get(key, []) if a != e["id"]]
                if hit:
                    found.append((e["id"], z.name, d, hit[0], show(tree(r))))
    return found, fails, tried


real, fails, tried = links("const")
print(f"limits of constants: {tried} tried, {fails} failed to evaluate, {len(real)} limit-parent links")
for b, z, d, a, sh in real:
    print(f"  {b}: {z} -> {d} gives the shape of {a}: {sh[:80]}")
rng = random.Random(20261258)
null = []
for _ in range(10):
    f, fl, t = links("random", rng)
    null.append(len(f))
print(f"limits of random variables (same count of limits per formula), 10 repetitions: links {null}; mean {sum(null) / len(null):.1f}")
print(f"gate (real {len(real)} above the maximum of the 10 repetitions {max(null)}): {len(real) > max(null)}")


print("\nreading (b), added after reading (a) (post hoc): shapes of at least 3 nodes, so that m*v counts")
real_b, _, tried_b = links("const", min_nodes=3)
print(f"limits of constants: {len(real_b)} links of {tried_b} limits")
for b, z, d, a, sh in real_b:
    print(f"  {b}: {z} -> {d} gives the shape of {a}: {sh[:70]}")
rng = random.Random(20261259)
null_b = [len(links("random", rng, min_nodes=3)[0]) for _ in range(10)]
print(f"random-variable limits, 10 repetitions: {null_b}; mean {sum(null_b) / len(null_b):.1f}; real above the maximum: {len(real_b) > max(null_b)}")
