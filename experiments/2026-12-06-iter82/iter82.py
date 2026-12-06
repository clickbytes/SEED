from __future__ import annotations
import sympy as sp
from seed import feynman
from seed.corpus import load

forms = [(e["id"], e["expr"]) for e in feynman.load() + feynman.load_bonus()]
forms += [(e.eid, e.rhs) for e in load() if isinstance(e.rhs, sp.Basic)]

def has_pi(ex):
    return ex.has(sp.pi)

def run(names, make, label):
    sel = [(i, ex) for i, ex in forms if any(s.name in names for s in ex.free_symbols)]
    base = sum(has_pi(ex) for _, ex in sel)
    print(f"{label}: {len(sel)} formulas contain it; with pi before substitution: {base}")
    res = {}
    for c in (1, 2, 3, 4, 6, 8):
        n = 0
        for i, ex in sel:
            sub = {s: make(c) for s in ex.free_symbols if s.name in names}
            ex2 = sp.powsimp(sp.expand_power_base(ex.xreplace(sub), force=True))
            n += has_pi(ex2)
        res[c] = n
    best = min(res.values())
    print("   with pi after substitution, by c:", res, "; minimum at c =", [c for c, v in res.items() if v == best])
    return res

k, g, hb = sp.Symbol("k_new", positive=True), sp.Symbol("g_new", positive=True), sp.Symbol("hb_new", positive=True)
run({"epsilon", "epsilon_0"}, lambda c: 1 / (c * sp.pi * k), "epsilon -> 1/(c pi k)")
run({"G"}, lambda c: g / (c * sp.pi), "G -> g/(c pi)")
run({"h"}, lambda c: c * sp.pi * hb, "h -> c pi hb")

print("\nreading (b), post hoc: the registered count cannot depend on c (pi cancels for every c); count instead the numeric atoms (numbers and pi) over the formulas, which does depend on c")
def natoms(ex):
    return sum(1 for t in sp.preorder_traversal(ex) if t.is_Number or t == sp.pi)
def run_b(names, make, label):
    sel = [(i, ex) for i, ex in forms if any(s.name in names for s in ex.free_symbols)]
    base = sum(natoms(ex) for _, ex in sel)
    res = {}
    for c in (1, 2, 3, 4, 6, 8):
        res[c] = sum(natoms(sp.powsimp(sp.expand_power_base(ex.xreplace({s: make(c) for s in ex.free_symbols if s.name in names}), force=True))) for _, ex in sel)
    best = min(res.values())
    print(f"{label}: numeric atoms before {base}; after, by c: {res}; minimum at c = {[c for c, v in res.items() if v == best]}")
run_b({"epsilon", "epsilon_0"}, lambda c: 1 / (c * sp.pi * k), "epsilon")
run_b({"G"}, lambda c: g / (c * sp.pi), "G")
run_b({"h"}, lambda c: c * sp.pi * hb, "h")
