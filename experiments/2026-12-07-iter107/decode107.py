"""Recover formulas of at most 6 leaves for given values by inverting the last operation."""
import math, sys, json
import numpy as np
from seed import meter
lv = meter.enumerate_levels([1.0], 5)              # levels 1..4 whole (with strings); level 5 only near 1
L = {k: sorted(lv[k]) for k in (1, 2, 3, 4)}
arr = {k: np.array([v for v, _ in L[k]]) for k in L}
def lookup(k, b, tol):
    """strings of level-k (<= k leaves) formulas with value within relative tol of b"""
    out = []
    if b <= 0 or not math.isfinite(b): return out
    for kk in range(1, min(k, 4) + 1):
        a = arr[kk]; i = np.searchsorted(a, b * (1 - tol)); j = np.searchsorted(a, b * (1 + tol))
        out += [L[kk][x][1] for x in range(i, j)]
    return out
def inv_ops(a, v):
    """possible partners b such that op(a, b) = v, with op names"""
    c = [("+", v - a, lambda x, y: f"({x}+{y})"), ("*", v / a, lambda x, y: f"({x}*{y})"),
         ("a-b", a - v, lambda x, y: f"({x}-{y})"), ("b-a", a + v, lambda x, y: f"({y}-{x})"),
         ("a/b", a / v, lambda x, y: f"({x}/{y})"), ("b/a", a * v, lambda x, y: f"({y}/{x})")]
    if a != 1.0 and v > 0: c.append(("a^b", math.log(v) / math.log(a), lambda x, y: f"({x}^{y})"))
    if v > 0 and abs(math.log(v) / a) < 700: c.append(("b^a", math.exp(math.log(v) / a), lambda x, y: f"({y}^{x})"))
    return c
import re
def value_of(f):
    g = re.sub(r"pi", "math.pi", f).replace("^", "**")
    g = re.sub(r"(?<![\w.])e(?![\w.(])", "math.e", g)
    try: return eval(g, {"math": math})
    except Exception: return float("nan")
def decode(v, k, tol, depth=0):
    if k <= 4:
        return lookup(k, v, tol)[:2]
    found = []
    for i in range(1, k // 2 + 1):
        for kk in range(1, i + 1):
            for av, s in L[kk]:
                for name, b, fmt in inv_ops(av, v):
                    if not (b > 0 and math.isfinite(b)): continue
                    for sb in (lookup(k - i, b, tol) if k - i <= 4 else decode(b, k - i, tol, depth + 1)):
                        cand = fmt(s, sb)
                        vv = value_of(cand)
                        if isinstance(vv, (int, float)) and math.isfinite(vv) and abs(vv / v - 1) < 5e-11:
                            found.append(cand)
                            if len(found) >= 3: return found
    return found
cases = {"proton mag. mom. to nuclear magneton ratio": (2.792847346, None), }
if __name__ == "__main__":
    data = json.load(open("results-k6.json"))
    want = ["proton mag. mom. to nuclear magneton ratio", "1/alpha / mu_p/mu_N", "mu_p/mu_N / m_n/m_p", "(mu_p/mu_N)^2"]
    for n, v, u, er, s, c in data:
        if n in want:
            e = er["6"]
            for sign in (+1, -1):
                tv = v * (1 + sign * e)
                f = decode(tv, 6, 2e-11)
                if f:
                    ev = eval(f[0].replace("^", "**").replace("pi", "math.pi").replace("e)", "math.e)") ) if False else None
                    print(f"{n}: value {v:.10f}, best 6-leaf error {e:.2e} ({e/u:.2f} sigma); formula: {f[0]}  -> {value_of(f[0]):.12f}")
                    break
            else:
                print(f"{n}: not decoded")
