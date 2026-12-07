"""Iteration 133, preparation: parse the two CC0 corpora of Constantin et al. into sympy expressions (no statistic of the formulas)."""
from __future__ import annotations

import csv
import re
from pathlib import Path

import sympy as sp

DATA = Path(__file__).resolve().parents[2] / "data/physics-formulae-patterns"
FUNCS = {"exp": sp.exp, "log": sp.log, "sqrt": sp.sqrt, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "sinh": sp.sinh, "cosh": sp.cosh,
         "tanh": sp.tanh, "arctan": sp.atan, "atan": sp.atan, "arcsin": sp.asin, "arccos": sp.acos, "Abs": sp.Abs, "abs": sp.Abs,
         "coth": sp.coth, "sech": lambda z: 1 / sp.cosh(z), "csch": lambda z: 1 / sp.sinh(z), "sec": sp.sec, "cot": sp.cot, "arcsinh": sp.asinh, "arccosh": sp.acosh, "arctanh": sp.atanh}
COL = {"Wiki": 2, "Inflation": 2, "Feynman": 3}


def parse(formula: str):
    formula = re.sub(r"\blambda\b", "lam", formula)   # lambda is a Python keyword
    ids = set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", formula)) - set(FUNCS) - {"pi"}
    loc = dict(FUNCS)
    loc.update({n: sp.Symbol(n, positive=True) for n in sorted(ids)})
    loc["pi"] = sp.pi
    return sp.sympify(formula, locals=loc)


def load(name: str):
    """Returns (list of (id, expr), list of (id, formula, error))."""
    ok, bad = [], []
    text = (DATA / f"{name}.csv").read_text(encoding="utf-8-sig")
    for r in list(csv.reader(text.splitlines(), delimiter=";"))[1:]:
        col = COL[name]
        if len(r) <= col or not r[col].strip():
            continue
        ident = (r[0] or name) + ":" + r[1]
        try:
            ok.append((f"{name}:{ident}", parse(r[col])))
        except Exception as e:  # noqa: BLE001
            bad.append((ident, r[col], str(e)[:60]))
    return ok, bad


if __name__ == "__main__":
    for name in ("Wiki", "Inflation"):
        ok, bad = load(name)
        print(f"{name}: parsed {len(ok)}, failed {len(bad)}")
        for b in bad:
            print("   failed:", b)
        for i, ex in ok[:3]:
            print("   ", i, ex)
