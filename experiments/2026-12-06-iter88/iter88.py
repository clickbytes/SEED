from __future__ import annotations
import sympy as sp
from pathlib import Path

root = Path(__file__).resolve().parents[1]
h70 = (root / "2026-12-06-iter70" / "iter70.py").read_text(encoding="utf-8").replace("\r\n", "\n").split("tp = fp = fn = 0")[0]
ns = {}
exec(compile(h70, "iter70-head", "exec"), ns)
find, t, D = ns["find"], ns["t"], ns["D"]
m, k, g, l1, l2, m1, m2, R, w, M, mu, c1, K = sp.symbols("m k g l1 l2 m1 m2 R w M mu c1 K", positive=True)
th1, th2, th, ph, rr, X, r = [sp.Function(n)(t) for n in ("th1", "th2", "th", "ph", "rr", "X", "r")]
cth = sp.cos
CASES = {
    "double pendulum": ((m1 + m2) * l1**2 * D(th1)**2 / 2 + m2 * l2**2 * D(th2)**2 / 2 + m2 * l1 * l2 * D(th1) * D(th2) * cth(th1 - th2) + (m1 + m2) * g * l1 * cth(th1) + m2 * g * l2 * cth(th2), [th1, th2], {"E"}),
    "bead on rotating hoop": (m * R**2 * (D(th)**2 + w**2 * sp.sin(th)**2) / 2 + m * g * R * cth(th), [th], {"E"}),
    "spherical pendulum": (m * R**2 * (D(th)**2 + sp.sin(th)**2 * D(ph)**2) / 2 + m * g * R * cth(th), [th, ph], {"E", "p_ph"}),
    "central, spherical coordinates": (m * (D(rr)**2 + rr**2 * D(th)**2 + rr**2 * sp.sin(th)**2 * D(ph)**2) / 2 + K / rr, [rr, th, ph], {"E", "p_ph"}),
    "two-body, CM and relative": (M * D(X)**2 / 2 + mu * D(r)**2 / 2 - K * r**2 / 2, [X, r], {"E", "p_X"}),
}
tp = fp = fn = 0
for name, (L, coords, exp) in CASES.items():
    got = find(L, coords)
    tp += len(got & exp); fp += len(got - exp); fn += len(exp - got)
    print(f"{name} | expected {sorted(exp)} | found {sorted(got)}" + ("" if got == exp else "   <-- differs"))
print(f"generalised-coordinate cases: recall {tp}/{tp + fn}; unexpected {fp}")
brk = rep = 0
for name, (L, coords, exp) in CASES.items():
    for e in sorted(exp):
        if e == "E":
            L2, gone = L + c1 * t * sp.Symbol("wd"), "E"
        else:
            qq = next(cc for cc in coords if cc.func.__name__ == e[2:])
            L2, gone = L + c1 * qq**2, e
        brk += 1; rep += gone in find(L2, coords)
print(f"controls: {brk} broken; still reported {rep}")

x, y, vx, vy = sp.symbols("x y vx vy")
T = m * (vx**2 + vy**2) / 2
def rot(L):
    dL = sp.expand(sp.simplify(sp.diff(L, x) * (-y) + sp.diff(L, y) * x + sp.diff(L, vx) * (-vy) + sp.diff(L, vy) * vx))
    if dL == 0:
        return True
    P = sp.Poly(dL, vx, vy)
    if P.total_degree() > 1:
        return False
    a, b, c0 = P.coeff_monomial(vx), P.coeff_monomial(vy), P.coeff_monomial(1)
    return sp.simplify(c0) == 0 and sp.simplify(sp.diff(a, y) - sp.diff(b, x)) == 0
B = sp.Symbol("B", positive=True)
CART = {
    "isotropic potential": (T - K * (x**2 + y**2)**2, True),
    "coupling k x y": (T - k * x * y, False),
    "Landau gauge with central trap": (T + B * x * vy - k * (x**2 + y**2) / 2, True),
}
ok = sum(rot(L) == e for L, e in CART.values())
for n, (L, e) in CART.items():
    print(f"{n}: expected {e}, found {rot(L)}")
print(f"Cartesian: {ok}/{len(CART)}; controls: {sum(rot(L + c1 * x**2) for L, e in CART.values() if e)} of {sum(e for _, e in CART.values())} still reported")
