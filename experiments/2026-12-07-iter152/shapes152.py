"""Iteration 152: group the 22 observables of iteration 123 by the shape of their dependence on the constants.
Plan: docs/iterations/iter-152.md. Reads the exponent matrix of iteration 123 (revision 2); stdlib and numpy only."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
src = (ROOT / "experiments/2026-12-07-iter123/output-scale123-rev2.txt").read_text(encoding="utf-8").splitlines()
i0 = next(i for i, l in enumerate(src) if l.startswith("observable"))
cols = src[i0].split()[1:]
names, rows = [], []
for l in src[i0 + 1:]:
    m = re.match(r"^(\d+) (.+?)\s{2,}(\S.*)$", l)
    if not m:
        break
    vals = [0.0 if v == "." else float(v) for v in m.group(3).split()]
    assert len(vals) == len(cols)
    names.append(f"{m.group(1)} {m.group(2).strip()}")
    rows.append(vals)
M = np.array(rows)
assert M.shape == (22, len(cols))

FIELD = {15: "electroweak", 16: "electroweak", 22: "flavour/tau", 8: "hadrons", 9: "hadrons", 21: "hadrons/muon",
         10: "nuclear", 11: "nuclear", 12: "nuclear", 13: "nuclear", 14: "stars", 1: "atoms", 2: "atoms", 3: "atoms",
         5: "atoms", 7: "atoms", 20: "atoms", 17: "cosmology", 18: "cosmology", 19: "cosmology", 4: "molecules/hyperfine",
         6: "molecules/hyperfine"}
num = [int(n.split()[0]) for n in names]


def groups(A, thr=0.90):
    U = A / np.linalg.norm(A, axis=1, keepdims=True)
    C = np.abs(U @ U.T)
    n = len(A)
    parent = list(range(n))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            if C[i, j] >= thr:
                parent[find(i)] = find(j)
                pairs.append((i, j, C[i, j]))
    comp = {}
    for i in range(n):
        comp.setdefault(find(i), []).append(i)
    return sorted(comp.values(), key=lambda g: (-len(g), g[0])), pairs, C


for label, keep in [("(a) all columns", [c for c in cols]), ("(b) without v_MPl (the unit)", [c for c in cols if c != "v_MPl"])]:
    idx = [cols.index(c) for c in keep]
    A = M[:, idx]
    ok = np.linalg.norm(A, axis=1) > 0
    sub = [i for i in range(22) if ok[i]]
    gs, pairs, C = groups(A[sub])
    print(f"\n== {label}: {len(sub)} observables with a nonzero row ==")
    if len(sub) < 22:
        print("   rows that are zero here (they depend only on the unit):", [names[i] for i in range(22) if not ok[i]])
    for g in gs:
        mem = [sub[k] for k in g]
        fields = sorted({FIELD[num[i]] for i in mem})
        tag = "  <- across fields" if len(fields) > 1 else ""
        print(f"   group of {len(mem)} ({', '.join(fields)}){tag}: " + "; ".join(names[i] for i in mem))
    cross = [(sub[i], sub[j], c) for i, j, c in pairs if FIELD[num[sub[i]]] != FIELD[num[sub[j]]]]
    print(f"   pairs from different fields with |cos| >= 0.90: {len(cross)}")
    for i, j, c in sorted(cross, key=lambda t: -t[2]):
        print(f"      {c:.3f}  {names[i]} [{FIELD[num[i]]}]  ~  {names[j]} [{FIELD[num[j]]}]")
    nf = len({FIELD[num[i]] for i in sub})
    print(f"   {len(gs)} shape groups against {nf} fields")

# (c) described after the run, not in the plan: which column carries each cross-field shape, and the grouping without it
print("\n== (c) described after the run (not in the plan) ==")
for i in [3, 4, 5, 7, 8, 13, 16, 19, 0, 1, 9]:
    r = M[i]
    top = np.argsort(-np.abs(r))[:3]
    share = (r[top] ** 2) / np.sum(r ** 2)
    print(f"   {names[i]:38s} " + "; ".join(f"{cols[k]} {r[k]:+.2f} ({s:.0%})" for k, s in zip(top, share)))
idx = [k for k, c in enumerate(cols) if c not in ("v_MPl", "alpha_s")]
A = M[:, idx]
sub = [i for i in range(22) if np.linalg.norm(A[i]) > 0]
gs, _, _ = groups(A[sub])
print(f"   without v_MPl and alpha_s: {len(gs)} groups; those with more than one member:")
for g in gs:
    if len(g) > 1:
        print("      " + "; ".join(names[sub[k]] for k in g))
