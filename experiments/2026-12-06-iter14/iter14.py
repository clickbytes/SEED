"""Iteration 14: Kepler's third law and Moseley's law as positive controls on real data."""
from __future__ import annotations

import numpy as np

from seed import fit


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def run(grid, y, label, held=None, n_null=300, max_leaves=5):
    sp = fit.build(grid, leaves=("n", 1, 2, 3, 4), max_leaves=max_leaves)
    res = fit.search(sp, y, "scale", n_null=n_null, null="matched")
    f = sp.values[res.row]
    scale = float(np.mean(np.asarray(y) / f))
    dev = np.abs(np.asarray(y) / (scale * f) - 1)
    print(f"{label}: {sp.size:,} shapes; best {res.expr}  p(chance) = {res.p_chance:.4f}; scale {scale:.5g}")
    print(f"  max deviation {dev.max():.2%}, median {np.median(dev):.2%}")
    print("  runner-ups:", "; ".join(f"{e} ({err:.2e})" for e, err in res.runner_ups[:3]))
    return sp, res, scale


def a1():
    section("14A1 - Kepler's third law from planetary data")
    a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19])
    T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01])
    sp, res, scale = run(a, T, "Mercury..Uranus")
    target = a ** 1.5
    same = fit.same_shape(sp, res.row, target)
    print(f"  same shape as a^(3/2): {same}")
    pred = scale * (30.07 ** 1.5) if same else float("nan")
    print(f"  held-out Neptune: a^(3/2) scaled gives {pred:.1f} y, actual 164.8 y, error {abs(pred / 164.8 - 1):.2%}")
    ok = same and res.p_chance < 0.01 and abs(pred / 164.8 - 1) < 0.01
    print(f"14A1 {'PASS' if ok else 'FAIL'}")


def a2():
    section("14A2 - Moseley's law from K-alpha energies")
    Z = np.arange(12, 31)
    E = np.array([1.254, 1.487, 1.740, 2.014, 2.308, 2.622, 2.957, 3.314, 3.692, 4.091,
                  4.511, 4.952, 5.415, 5.899, 6.404, 6.930, 7.478, 8.048, 8.639])
    sp, res, scale = run(Z, E, "Z = 12..30")
    ok = res.p_chance < 0.01
    sp2 = fit.build(Z, leaves=("n", 1, 2, 3, 4), max_leaves=3)
    shape = (Z - 1.0) ** 2
    dev = np.abs(E / (np.mean(E / shape) * shape) - 1)
    print(f"  for reference, (Z - 1)^2 with one fitted scale: max deviation {dev.max():.2%}, median {np.median(dev):.2%}")
    ok = ok and np.abs(E / (scale * sp.values[res.row]) - 1).max() < 0.03
    print(f"14A2 {'PASS' if ok else 'FAIL'}")


if __name__ == "__main__":
    a1()
    a2()
