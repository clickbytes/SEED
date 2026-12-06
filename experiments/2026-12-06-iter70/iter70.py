from __future__ import annotations
import sympy as sp

t = sp.Symbol("t")
m, k, g, B, q, M, l, K, c1 = sp.symbols("m k g B q M l K c1", positive=True)
x, y, z, x1, x2, r, phi, th, s = [sp.Function(n)(t) for n in ("x", "y", "z", "x1", "x2", "r", "phi", "th", "s")]
D = lambda f: sp.diff(f, t)

# name: (L, coordinates, expected conserved set)
CORPUS = {
    "free particle": (m * D(x) ** 2 / 2, [x], {"p_x", "E"}),
    "harmonic oscillator": (m * D(x) ** 2 / 2 - k * x ** 2 / 2, [x], {"E"}),
    "Kepler": (m * (D(r) ** 2 + r ** 2 * D(phi) ** 2) / 2 + K / r, [r, phi], {"E", "p_phi"}),
    "inverse square central": (m * (D(r) ** 2 + r ** 2 * D(phi) ** 2) / 2 - K / r ** 2, [r, phi], {"E", "p_phi"}),
    "uniform gravity": (m * (D(x) ** 2 + D(y) ** 2) / 2 - m * g * y, [x, y], {"p_x", "E"}),
    "projectile 3D": (m * (D(x) ** 2 + D(y) ** 2 + D(z) ** 2) / 2 - m * g * z, [x, y, z], {"p_x", "p_y", "E"}),
    "two free particles": (m * (D(x1) ** 2 + D(x2) ** 2) / 2, [x1, x2], {"p_x1", "p_x2", "E"}),
    "coupled oscillators": (m * (D(x1) ** 2 + D(x2) ** 2) / 2 - k * (x1 - x2) ** 2 / 2, [x1, x2], {"E"}),
    "Atwood": ((m + M) * D(s) ** 2 / 2 + (M - m) * g * s, [s], {"E"}),
    "pendulum": (m * l ** 2 * D(th) ** 2 / 2 + m * g * l * sp.cos(th), [th], {"E"}),
    "charged particle in B": (m * (D(x) ** 2 + D(y) ** 2) / 2 + q * B * x * D(y), [x, y], {"p_y", "E"}),
    "driven oscillator": (m * D(x) ** 2 / 2 - k * x ** 2 / 2 + x * sp.sin(t), [x], set()),
}

def find(L, coords):
    out = set()
    for qq in coords:
        if sp.simplify(sp.diff(L, qq)) == 0:
            out.add("p_" + qq.func.__name__)
    # explicit time dependence only: replace q(t) and q'(t) by plain symbols first
    sub = {}
    for qq in coords:
        sub[D(qq)] = sp.Symbol("d_" + qq.func.__name__)
    L0 = L.subs(sub)
    L0 = L0.subs({qq: sp.Symbol("q_" + qq.func.__name__) for qq in coords})
    if sp.simplify(sp.diff(L0, t)) == 0:
        out.add("E")
    return out

tp = fp = fn = 0
print("name | expected | found")
for name, (L, coords, exp) in CORPUS.items():
    got = find(L, coords)
    tp += len(got & exp); fp += len(got - exp); fn += len(exp - got)
    print(f"{name} | {sorted(exp)} | {sorted(got)}" + ("" if got == exp else "   <-- differs"))
print(f"recall {tp}/{tp + fn} = {tp / (tp + fn):.0%}; unexpected reports {fp}")

# controls: break each symmetry that was found
broken = reported = 0
for name, (L, coords, exp) in CORPUS.items():
    for e in sorted(exp):
        if e == "E":
            L2, gone = L + c1 * t * sp.Symbol("w"), "E"
        else:
            cn = e[2:]
            qq = next(c for c in coords if c.func.__name__ == cn)
            L2, gone = L + c1 * qq ** 2, e
        broken += 1
        reported += gone in find(L2, coords)
print(f"controls: {broken} symmetries broken by an added term; still reported {reported} ({reported / broken:.0%})")
