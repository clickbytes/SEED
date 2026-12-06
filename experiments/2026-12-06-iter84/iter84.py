from __future__ import annotations
import sympy as sp
from seed import feynman
from seed.corpus import load

forms = [(e["id"], e["expr"]) for e in feynman.load() + feynman.load_bonus()]
forms += [(e.eid, e.rhs) for e in load() if isinstance(e.rhs, sp.Basic)]
hb = sp.Symbol("hb_new", positive=True)
lost = kept = 0
rows = []
for i, ex in forms:
    hs = [s for s in ex.free_symbols if s.name == "h"]
    if not hs:
        continue
    before = ex.has(sp.pi)
    ex2 = sp.powsimp(sp.expand_power_base(ex.xreplace({hs[0]: 2 * sp.pi * hb}), force=True))
    after = ex2.has(sp.pi)
    rows.append((i, before, after, str(ex)[:55], str(ex2)[:55]))
for r in rows:
    print(f"{r[0]:18s} pi before {int(r[1])} after {int(r[2])} | {r[3]} -> {r[4]}")
print(f"formulas with h: {len(rows)}; with pi before: {sum(r[1] for r in rows)}; with pi after: {sum(r[2] for r in rows)}; lose every pi: {sum(r[1] and not r[2] for r in rows)}; gain pi: {sum((not r[1]) and r[2] for r in rows)}")
