from __future__ import annotations
import json, warnings, itertools
from collections import Counter
from fractions import Fraction
import numpy as np, sympy as sp
warnings.filterwarnings("ignore")
from dimmap94 import build, BASES
import glob
from seed import feynman

table, conflicts = build(sorted(glob.glob("../../data/wikipedia/*.json")))


FUNCS = {"sin", "cos", "tan", "exp", "log", "sqrt", "ln", "sinh", "cosh", "tanh", "asin", "acos", "atan", "Abs", "Derivative", "Integral", "Subs", "Function", "Symbol"}
def safe_sympify(text):
    import re as _re
    ids = set(_re.findall(r"[A-Za-z][A-Za-z0-9_]*", text)) - FUNCS
    loc = {n: sp.Symbol(n, positive=True) for n in ids}
    return sp.sympify(text, locals=loc)

def load(path):
    out = []
    for r in json.load(open(path, encoding="utf-8")):
        try:
            rhs = safe_sympify(r["rhs"]); lhs = safe_sympify(r["lhs"])
        except Exception:
            continue
        if rhs.atoms(sp.Derivative) or rhs.atoms(sp.Integral) or any(isinstance(a, sp.core.function.AppliedUndef) for a in rhs.atoms(sp.Function)) or lhs in rhs.free_symbols:
            continue
        out.append((r["tex"], lhs, rhs))
    return out

def annotated(eqs):
    out = []
    for tex, lhs, rhs in eqs:
        syms = {s.name for s in lhs.free_symbols | rhs.free_symbols}
        if all(n in table for n in syms):
            out.append((tex, lhs, rhs))
    return out

def homog(lhs, rhs):
    if not lhs.is_Symbol:
        return False, "lhs not a symbol"
    tab = {n: tuple(sp.Rational(x.numerator, x.denominator) for x in table[n]) for n in {s.name for s in lhs.free_symbols | rhs.free_symbols}}
    try:
        d = feynman.dim_of(rhs, tab)
    except Exception:
        return False, "inhomogeneous or unsupported"
    return tuple(sp.Rational(x) for x in d) == tab[lhs.name], "lhs differs"

for label, path in (("W1 (58, iteration 91 rules)", "equations-wikipedia.json"), ("W2 (widened)", "equations-wikipedia-wide.json")):
    base = load(path if path != "equations-wikipedia.json" else "../2026-12-06-iter91/equations-wikipedia.json")
    # W1 additionally needs the iteration 91 filters: those were applied in iter91.py after load; here we use the same file with the same loader filters
    an = annotated(base)
    print(f"\n{label}: {len(base)} equations after loader filters; annotated (every symbol in the external map): {len(an)}")
    ok = 0; bad = []
    for tex, lhs, rhs in an:
        res, why = homog(lhs, rhs)
        ok += res
        if not res:
            bad.append((str(lhs), str(rhs)[:50], why))
    print(f"   homogeneous: {ok} of {len(an)} ({(ok / len(an) if an else 0):.0%}); gate >= 90%: {an != [] and ok / len(an) >= 0.9}")
    for b in bad[:12]:
        print("     fail:", b)
print(f"\nmap: {len(table)} symbols; conflicts dropped {len(conflicts)}")
