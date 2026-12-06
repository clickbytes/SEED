from __future__ import annotations
import sympy as sp

x, y, vx, vy = sp.symbols("x y vx vy")
m, k, kx, ky, K, g, B, c1, q = sp.symbols("m k kx ky K g B c1 q", positive=True)
T = m * (vx ** 2 + vy ** 2) / 2

CASES = {
    "free particle 2D": (T, True),
    "isotropic oscillator": (T - k * (x ** 2 + y ** 2) / 2, True),
    "Cartesian Kepler": (T + K / sp.sqrt(x ** 2 + y ** 2), True),
    "anisotropic oscillator": (T - kx * x ** 2 / 2 - ky * y ** 2 / 2, False),
    "uniform gravity": (T - m * g * y, False),
    "Landau gauge B": (T + q * B * x * vy, False),
    "symmetric gauge B": (T + q * B * (x * vy - y * vx) / 2, True),
    "central plus uniform field": (T - k * (x ** 2 + y ** 2) / 2 - m * g * y, False),
}

def rotation_invariant(L):
    dx, dy, dvx, dvy = -y, x, -vy, vx          # rotation of positions and velocities
    dL = sp.diff(L, x) * dx + sp.diff(L, y) * dy + sp.diff(L, vx) * dvx + sp.diff(L, vy) * dvy
    return sp.simplify(dL) == 0

ok = 0
for name, (L, expected) in CASES.items():
    got = rotation_invariant(L)
    ok += got == expected
    print(f"{name}: expected {expected}, found {got}" + ("" if got == expected else "   <-- differs"))
print(f"classified correctly: {ok}/{len(CASES)}")
bad = 0; n = 0
for name, (L, expected) in CASES.items():
    if expected:
        n += 1
        bad += rotation_invariant(L + c1 * x ** 2)
print(f"controls: {n} invariant Lagrangians with c1*x^2 added; still reported invariant: {bad}")
