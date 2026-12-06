from __future__ import annotations
import sympy as sp
from pathlib import Path
root = Path(__file__).resolve().parents[1]
h70 = (root / "2026-12-06-iter70" / "iter70.py").read_text(encoding="utf-8").replace("\r\n", "\n").split("tp = fp = fn = 0")[0]
ns = {}; exec(compile(h70, "iter70-head", "exec"), ns)
find, t, D = ns["find"], ns["t"], ns["D"]
m, L, g, k, ell, M, mu, K, c1 = sp.symbols("m L g k ell M mu K c1", positive=True)
th1, th2, th, ph, rr, R, r = [sp.Function(n)(t) for n in ("th1", "th2", "th", "ph", "rr", "R", "r")]
CASES = {
    "coupled pendulums (Wikipedia: Pendulum)": (m * L**2 * (D(th1)**2 + D(th2)**2) / 2 - m * g * L * (2 - sp.cos(th1) - sp.cos(th2)) - k * L**2 * (th2 - th1)**2 / 2, [th1, th2], {"E"}),
    "spherical pendulum (Wikipedia: Hamiltonian mechanics)": (m * ell**2 * (D(th)**2 + sp.sin(th)**2 * D(ph)**2) / 2 + m * g * ell * sp.cos(th), [th, ph], {"E", "p_ph"}),
    "central potential, spherical (Wikipedia: Lagrangian mechanics)": (m * (D(rr)**2 + rr**2 * D(th)**2 + rr**2 * sp.sin(th)**2 * D(ph)**2) / 2 + K / rr, [rr, th, ph], {"E", "p_ph"}),
    "two bodies, CM and relative (Wikipedia: Lagrangian mechanics)": (M * D(R)**2 / 2 + mu * D(r)**2 / 2 - k * r**2 / 2, [R, r], {"E", "p_R"}),
}
tp = fp = fn = 0
for name, (Lg, coords, exp) in CASES.items():
    got = find(Lg, coords)
    tp += len(got & exp); fp += len(got - exp); fn += len(exp - got)
    print(f"{name} | expected {sorted(exp)} | found {sorted(got)}" + ("" if got == exp else "   <-- differs"))
print(f"recall {tp}/{tp + fn}; unexpected {fp}")
brk = rep = 0
for name, (Lg, coords, exp) in CASES.items():
    for e in sorted(exp):
        if e == "E":
            L2, gone = Lg + c1 * t * sp.Symbol("wd"), "E"
        else:
            qq = next(cc for cc in coords if cc.func.__name__ == e[2:])
            L2, gone = Lg + c1 * qq**2, e
        brk += 1; rep += gone in find(L2, coords)
print(f"controls: {brk} broken; still reported {rep}")
