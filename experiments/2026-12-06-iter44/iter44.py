"""Iteration 44: two confounds of finding F001 (vocabulary null; constants as quantities)."""
from __future__ import annotations

import random
from collections import Counter

import sympy as sp

from seed.buckingham import dimension_matrix
from seed.corpus import load
from seed.corpus.other_sciences import combined

rnd = random.Random(20261244)


def k_of(names, reg):
    names = sorted(names)
    return len(names) - (dimension_matrix(names, reg).rank() if names else 0)


def vocabulary_null(cp, label, reps=20):
    reg = cp.registry
    eqs = list(cp)
    pool = sorted({n for e in eqs for n in e.free_names})
    real = Counter(min(k_of(e.free_names, reg), 3) for e in eqs)
    null = Counter()
    for _ in range(reps):
        for e in eqs:
            null[min(k_of(rnd.sample(pool, len(e.free_names)), reg), 3)] += 1
    n, m = len(eqs), len(eqs) * reps
    print(f"{label}: vocabulary {len(pool)} symbols, {n} laws")
    print(f"   real   k=0 {real[0]/n:5.1%}  k=1 {real[1]/n:5.1%}  k=2 {real[2]/n:5.1%}  k>=3 {real[3]/n:5.1%}")
    print(f"   random k=0 {null[0]/m:5.1%}  k=1 {null[1]/m:5.1%}  k=2 {null[2]/m:5.1%}  k>=3 {null[3]/m:5.1%}   (same sizes, symbols drawn from the field's own vocabulary)")
    print(f"   k=1 share among sets with k>=1: real {real[1]/(n-real[0]):.1%}, random {null[1]/max(1, m-null[0]):.1%}")


def constants_check(cp, label):
    reg = cp.registry
    eqs = list(cp)
    consts = {s.name for s in reg if s.value is not None and not s.is_dimensionless}
    used = Counter(n for e in eqs for n in e.free_names if n in consts)
    fixed = [e for e in eqs if k_of(e.free_names, reg) == 1]
    with_c = [e for e in fixed if e.free_names & consts]
    print(f"{label}: dimensional constants in use: {dict(used.most_common(8))}")
    print(f"   fixed laws {len(fixed)}; containing a dimensional constant {len(with_c)} ({len(with_c)/max(1,len(fixed)):.0%}); all laws containing one {sum(bool(e.free_names & consts) for e in eqs)}/{len(eqs)}")
    # natural-unit recount: constants set to 1 (removed as quantities; their dimensions identified)
    out = Counter()
    for e in eqs:
        cs = sorted(e.free_names & consts); rest = sorted(e.free_names - consts)
        if not rest:
            out["empty"] += 1; continue
        M = dimension_matrix(rest, reg)
        if cs:
            C = dimension_matrix(cs, reg)
            rank = sp.Matrix.hstack(M, C).rank() - C.rank()
        else:
            rank = M.rank()
        out[min(len(rest) - rank, 3)] += 1
    n = len(eqs)
    print(f"   natural-unit recount (each law's constants set to 1): k=0 {out[0]/n:5.1%}  k=1 {out[1]/n:5.1%}  k=2 {out[2]/n:5.1%}  k>=3 {out[3]/n:5.1%}  empty {out['empty']}")
    nc = [e for e in eqs if not (e.free_names & consts)]
    print(f"   laws with no dimensional constant: {len(nc)}; fixed among them {sum(k_of(e.free_names, reg) == 1 for e in nc)} ({sum(k_of(e.free_names, reg) == 1 for e in nc)/max(1,len(nc)):.0%})")


for cp, label in ((load(), "physics"), (combined(), "other sciences")):
    vocabulary_null(cp, label)
    constants_check(cp, label)
    print()
