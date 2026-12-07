"""Iteration 138 (plan: docs/iterations/iter-138.md): symmetries of the ODEBench systems against shape-matched nulls.
Review-128 item 7, route 2.

Classes per autonomous system x_i' = f_i(x):
  S  dimension of the scaling group x_i -> lambda^a_i x_i, t -> lambda^b t (exact weights);
  T  dimension of the translations v with Df v = 0 (Jacobian at 6 random points, SVD);
  Z  number of non-identity sign patterns s with f_i(s x) = s_i f_i(x);
  R  number of sign patterns s with f_i(s x) = -s_i f_i(x) (time reversal combined with sign flips).
The data file is read with ast (never executed). Run: python -I experiments/2026-12-07-iter138/sym138.py data/odebench/strogatz_equations.py
"""
import ast
import functools
import itertools
import multiprocessing as mp_
import random
import re
import sys
from pathlib import Path

import mpmath
import numpy as np
import sympy as sp

mpmath.mp.dps = 30
SEED = 138
N_NULL = 1000
VAR = re.compile(r"x_(\d+)")


def _lit(node):
    """Literal evaluation that also accepts arithmetic on numbers (the file writes one constant as 8./3.);
    numbers become exact fractions. Nothing is executed."""
    from fractions import Fraction
    if isinstance(node, ast.Constant):
        v = node.value
        return Fraction(repr(v)) if isinstance(v, float) else v
    if isinstance(node, ast.List):
        return [_lit(e) for e in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(_lit(e) for e in node.elts)
    if isinstance(node, ast.Dict):
        return {_lit(k): _lit(v) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _lit(node.operand)
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        a, b = Fraction(_lit(node.left)), Fraction(_lit(node.right))
        return {ast.Add: a + b, ast.Sub: a - b, ast.Mult: a * b, ast.Div: a / b}[type(node.op)]
    raise ValueError(f"not a literal: {ast.dump(node)[:80]}")


def load(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "equations" for t in node.targets):
            return _lit(node.value)
    raise ValueError("no equations list")


def to_sympy(eq, consts, n):
    X = sp.symbols(f"x_0:{n}", real=True)
    loc = {f"x_{i}": X[i] for i in range(n)}
    loc.update({f"c_{k}": sp.Rational(str(v)) for k, v in enumerate(consts)})
    parts = [p.strip().replace("^", "**") for p in eq.split("|")]
    return [sp.sympify(p, locals=loc, rational=True) for p in parts], X


# ------------------------------------------------------------------ S: scaling weights
def scaling_dim(F, X):
    n = len(X)
    zero = sp.zeros(1, n + 1)
    cons = []

    def unit(j):
        v = sp.zeros(1, n + 1); v[0, j] = 1; return v

    def w(e):
        if e.is_Number or e.is_NumberSymbol:
            return zero
        if e.is_Symbol:
            return unit(X.index(e))
        if e.is_Add:
            ws = [w(a) for a in e.args]
            cons.extend(x - ws[0] for x in ws[1:])
            return ws[0]
        if e.is_Mul:
            return sum((w(a) for a in e.args), zero)
        if e.is_Pow:
            base, ex = e.args
            if ex.is_Number:
                return ex * w(base)
            cons.append(w(base)); cons.append(w(ex)); return zero
        if isinstance(e, sp.Abs):
            return w(e.args[0])
        if isinstance(e, sp.Function):
            for a in e.args:
                cons.append(w(a))
            return zero
        raise ValueError(f"unhandled node {e.func}")

    for i, f in enumerate(F):
        cons.append(w(f) - (unit(i) - unit(n)))
    A = sp.Matrix.vstack(*cons)
    return (n + 1) - A.rank()


# ------------------------------------------------------------------ numerical checks
def points(n, k, seed):
    r = random.Random(seed)
    return [[mpmath.mpf(r.uniform(0.3, 2.0)) for _ in range(n)] for _ in range(k)]


def translation_dim(F, X):
    n = len(X)
    Jf = sp.lambdify(X, sp.Matrix(F).jacobian(X), modules="mpmath")
    rows = []
    for p in points(n, 6, SEED + 1):
        M = Jf(*p)
        rows.append(np.array([[complex(M[i, j]) for j in range(n)] for i in range(n)]))
    A = np.vstack(rows)
    s = np.linalg.svd(A, compute_uv=False)
    rank = int((s > 1e-9 * max(s.max(), 1e-300)).sum()) if s.size else 0
    return n - rank


def close(a, b):
    return abs(a - b) <= mpmath.mpf("1e-20") + mpmath.mpf("1e-15") * (abs(a) + abs(b))


def sign_counts(F, X):
    n = len(X)
    fs = [sp.lambdify(X, f, modules="mpmath") for f in F]
    pts = points(n, 5, SEED + 2)
    base = [[mpmath.mpc(f(*p)) for f in fs] for p in pts]
    Z = R = 0
    for s in itertools.product((1, -1), repeat=n):
        okZ = okR = True
        for p, b in zip(pts, base):
            q = [si * pi for si, pi in zip(s, p)]
            try:
                v = [mpmath.mpc(f(*q)) for f in fs]
            except (ValueError, ZeroDivisionError):
                okZ = okR = False; break
            okZ &= all(close(v[i], s[i] * b[i]) for i in range(n))
            okR &= all(close(v[i], -s[i] * b[i]) for i in range(n))
            if not (okZ or okR):
                break
        if okZ and any(si == -1 for si in s):
            Z += 1
        if okR:
            R += 1
    return Z, R


@functools.lru_cache(maxsize=None)
def analyze(eq, consts, n):
    F, X = to_sympy(eq, list(consts), n)
    X = list(X)
    return scaling_dim(F, X), translation_dim(F, X), *sign_counts(F, X)


def relabel(eq, n, rng):
    return VAR.sub(lambda m: f"x_{rng.randrange(n)}", eq)


def null_draw(args):
    k, systems = args
    rng = random.Random(SEED * 100003 + k)
    tot = [0, 0, 0, 0]
    for eq, consts, n in systems:
        r = analyze(relabel(eq, n, rng), consts, n)
        for j in range(4):
            tot[j] += r[j] >= 1
    return tot


if __name__ == "__main__":
    eqs = load(sys.argv[1])
    print(f"ODEBench entries: {len(eqs)}")

    print("\nINSTRUMENT GATE O-G1 (planted systems; expected S, T, Z, R)")
    planted = [
        ("x' = -x^3", "- x_0^3", [], 1, (1, 0, 1, 0)),
        ("x' = -x abs(x)", "- x_0 * abs(x_0)", [], 1, (1, 0, 1, 0)),
        ("x' = x log(x)", "x_0 * log(x_0)", [], 1, (0, 0, 0, 0)),
        ("harmonic oscillator", "x_1 | - 2 * x_0", [], 2, (1, 0, 1, 2)),
        ("pendulum", "x_1 | - 2 * sin(x_0)", [], 2, (0, 0, 1, 2)),
        ("Lorenz (10, 28, 8/3)", "c_0 * (x_1 - x_0) | c_1 * x_0 - x_1 - x_0 * x_2 | x_0 * x_1 - c_2 * x_2", [10, 28, "8/3"], 3, (0, 0, 1, 0)),
        ("x0' = x1, x1' = -x1", "x_1 | - x_1", [], 2, (1, 1, 1, 0)),
    ]
    g1 = True
    for lab, eq, c, n, want in planted:
        got = analyze(eq, tuple(c), n)
        g1 &= tuple(got) == want
        print(f"  {lab:22s} got {tuple(got)} expected {want}")
    print(f"  O-G1 -> {'met' if g1 else 'NOT MET'}")
    if not g1:
        sys.exit("instrument gate O-G1 not met: nothing is read")

    print("\nPARSER GATE O-G0 and observed symmetries")
    seen = {}; bad = []
    for e in eqs:
        key = re.sub(r"\s+", "", e["eq"])
        try:
            r = analyze(e["eq"], tuple(e["consts"][0]), e["dim"])
        except Exception as ex:  # recorded as an exclusion
            bad.append((e["id"], repr(ex)[:80])); continue
        if key in seen:
            print(f"  id {e['id']:2d} duplicate of id {seen[key][0]} ({e['eq_description'][:50]})"); continue
        seen[key] = (e["id"], e["dim"], e["eq_description"], r, e["eq"], tuple(e["consts"][0]))
    print(f"  O-G0: {len(eqs) - len(bad)} of {len(eqs)} parsed; exclusions: {bad if bad else 'none'} -> {'met' if not bad else 'NOT MET'}")
    if bad:
        sys.exit("parser gate O-G0 not met: nothing is read")
    print("\n  id dim  S T Z R  system")
    for k, (i, d, desc, r, _, _) in seen.items():
        print(f"  {i:2d}  {d}   {r[0]} {r[1]} {r[2]} {r[3]}  {desc[:70]}")
    one = [v for v in seen.values() if v[1] == 1]
    multi = [v for v in seen.values() if v[1] >= 2]
    lab = ("S", "T", "Z", "R")
    print(f"\n  one-dimensional unique systems: {len(one)}; with S/T/Z/R >= 1: " + ", ".join(f"{lab[j]} {sum(v[3][j] >= 1 for v in one)}" for j in range(4)) + " (descriptive)")
    obs = [sum(v[3][j] >= 1 for v in multi) for j in range(4)]
    print(f"  unique systems of dimension >= 2: {len(multi)}; observed N_S {obs[0]}, N_T {obs[1]}, N_Z {obs[2]}, N_R {obs[3]}")

    print(f"\nNULL: {N_NULL} joint relabellings of the variable occurrences (seed {SEED})")
    systems = [(v[4], v[5], v[1]) for v in multi]
    with mp_.Pool(8) as pool:
        draws = pool.map(null_draw, [(k, systems) for k in range(N_NULL)], chunksize=10)
    D = np.array(draws)
    for j in range(4):
        col = D[:, j]
        p_hi = (1 + int((col >= obs[j]).sum())) / (N_NULL + 1)
        p_lo = (1 + int((col <= obs[j]).sum())) / (N_NULL + 1)
        verdict = "lead (p <= 0.0125)" if p_hi <= 0.0125 else "no evidence"
        print(f"  N_{lab[j]}: observed {obs[j]}; null mean {col.mean():.2f}, 2.5/50/97.5/99th pct {np.percentile(col, 2.5):.0f}/{np.percentile(col, 50):.0f}/{np.percentile(col, 97.5):.0f}/{np.percentile(col, 99):.0f}, max {col.max()}; "
              f"upper p = {p_hi:.4f} -> {verdict}; lower tail p = {p_lo:.4f} (descriptive)")
    for j in range(4):
        print(f"  systems of dimension >= 2 with {lab[j]} >= 1: " + ", ".join(f"{v[0]}" for v in multi if v[3][j] >= 1))
