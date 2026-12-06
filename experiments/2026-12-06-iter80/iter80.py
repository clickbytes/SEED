from __future__ import annotations
import numpy as np, sympy as sp
from seed import feynman
from seed.corpus import load
from seed.symbols import REGISTRY

TABLE = {(2, 1), (1, 2), (4, 2), (sp.Rational(4, 3), 3)}
rows = []

def length_names(corp, i, names):
    out = []
    for n in names:
        try:
            if corp == "F":
                v = feynman.dim(feynman.ASSIGN[i][n])
                isl = dict(zip(feynman.BASES, v)) == {**{b: 0 for b in feynman.BASES}, "L": 1}
            else:
                d = REGISTRY[n].dimension.as_dict()
                isl = {k: x for k, x in d.items() if x != 0} == {"L": 1}
        except Exception:
            isl = False
        if isl:
            out.append(n)
    return out

def analyse(corp, i, ex):
    if not ex.is_Mul and not ex.is_Pow:
        return
    facs = sp.Mul.make_args(ex)
    if not all(f.is_number or f.is_Symbol or (f.is_Pow and f.base.is_Symbol) for f in facs):
        return
    coef = sp.Integer(1); s = 0; powers = {}
    for f in facs:
        if f.is_number:
            c = f
            if c.has(sp.pi):
                k = sp.simplify(sp.log(sp.Abs(c).subs(sp.pi, sp.E)) ) if False else None
                ratio = sp.nsimplify(c / sp.pi)
                if ratio.is_rational:
                    s = 1; coef *= ratio; continue
                ratio = sp.nsimplify(c * sp.pi)
                if ratio.is_rational:
                    s = -1; coef *= ratio; continue
                return
            coef *= c
        else:
            b, e = (f.base, f.exp) if f.is_Pow else (f, 1)
            if b == sp.pi:
                s = int(e) if e in (1, -1) else 0
                if not s: return
            else:
                powers[b.name] = e
    if s == 0:
        return
    ln = [n for n in length_names(corp, i, powers)]
    if len(ln) != 1:
        return
    p = powers[ln[0]]
    q = coef if s == 1 else 1 / coef
    q = sp.Rational(abs(q))
    rows.append((corp, i, s, q, p, ex))

for e in feynman.load() + feynman.load_bonus():
    analyse("F", e["id"], e["expr"])
for e in load():
    if isinstance(e.rhs, sp.Basic):
        analyse("O", e.eid, e.rhs)

def match(s, q, p):
    return (q, abs(p)) in TABLE and (p > 0) == (s > 0)

real = [r for r in rows if match(r[2], r[3], r[4])]
print(f"eligible monomials with pi^(+-1) and exactly one length variable: {len(rows)}; matching the table: {len(real)}")
for r in rows:
    print("  ", "MATCH" if match(r[2], r[3], r[4]) else "miss ", r[0], r[1], "s", r[2], "q", r[3], "p_L", r[4], "|", str(r[5])[:50])
rng = np.random.default_rng(20261280)
ps = [r[4] for r in rows]
cnt = []
for _ in range(10000):
    perm = rng.permutation(len(ps))
    cnt.append(sum(match(rows[k][2], rows[k][3], ps[perm[k]]) for k in range(len(rows))))
cnt = np.array(cnt)
print(f"null (permuting length exponents): mean {cnt.mean():.1f}, 95% [{np.percentile(cnt,2.5):.0f}, {np.percentile(cnt,97.5):.0f}]; real {len(real)}; above: {len(real) > np.percentile(cnt,97.5)}")

print("\nreading (b), post hoc: the table gains (4, 1), the potential of a point source (integral of the 4 pi r^2 area law); all else unchanged")
TABLE.add((4, 1))
real_b = [r for r in rows if match(r[2], r[3], r[4])]
cnt_b = np.array([sum(match(rows[k][2], rows[k][3], ps[perm[k]]) for k in range(len(rows))) for perm in (rng.permutation(len(ps)) for _ in range(10000))])
print(f"real {len(real_b)} of {len(rows)}; null mean {cnt_b.mean():.1f}, 95% [{np.percentile(cnt_b,2.5):.0f}, {np.percentile(cnt_b,97.5):.0f}]; above: {len(real_b) > np.percentile(cnt_b,97.5)}")
