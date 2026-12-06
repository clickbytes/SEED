"""Iteration 7: Slater-rule magnitudes (7T1), pooled sign test (7T2), exceptions (7T3)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from seed.atlas import shells

RNG = np.random.default_rng(20261212)
DATA = json.loads((Path(__file__).resolve().parents[2] / "data/ionization/ionization-energies.json").read_text(encoding="utf-8"))["elements"]
RY = 13.606
NSTAR = {1: 1.0, 2: 2.0, 3: 3.0, 4: 3.7, 5: 4.0, 6: 4.2, 7: 4.4}


def ie(Z, k):
    v = DATA[str(Z)]["kJ_per_mol"].get(str(k))
    return None if v is None else v / 96.485


def group(n, l):
    return (n, 0) if l <= 1 else (n, l)               # s and p of one n share a group


def order_key(g):
    return (g[0], 0) if g[1] == 0 else (g[0], g[1])


def zeff(occ, outer):
    """Slater's rules for one electron in subshell ``outer`` = (n, l)."""
    n, l = outer
    g = group(n, l)
    s = 0.0
    for (m, ll, k) in occ:
        cnt = k - (1 if (m, ll) == outer else 0)
        if cnt <= 0:
            continue
        h = group(m, ll)
        if h == g:
            s += cnt * (0.30 if (n == 1) else 0.35)
        elif l <= 1:                                   # s or p electron
            if m == n - 1:
                s += cnt * 0.85
            elif m < n - 1:
                s += cnt * 1.00
        else:                                           # d or f electron
            if order_key(h) < order_key(g):
                s += cnt * 1.00
    return s


def predict_ie1(Z, amended=False):
    occ = shells.madelung_fill(Z)
    key = (lambda nl: (nl[0], nl[1])) if amended else (lambda nl: nl[0] + 0.8 * nl[1])
    outer = max(((n, l) for n, l, k in occ), key=key)
    z = Z - zeff(occ, outer)
    return RY * z * z / NSTAR[outer[0]] ** 2


def spearman(a, b):
    ra = np.argsort(np.argsort(a)); rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def predicted_drop(N):
    a = {(n, l): k for n, l, k in shells.madelung_fill(N)}
    b = {(n, l): k for n, l, k in shells.madelung_fill(N + 1)}
    new = [key for key in b if b[key] != a.get(key, 0)][0]
    if new not in a:
        return True
    g = 2 * new[1] + 1
    return g > 1 and b[new] == g + 1


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def t1(amended=False):
    section("7T1 - Slater-rule magnitudes of the first ionisation energy, Z = 1..54"
            + (" -- AMENDED: outermost = highest n, then highest l (the registered rule picked 3d over 4s for Cu)" if amended else " -- as registered"))
    Z = np.arange(1, 55)
    pred = np.array([predict_ie1(int(z), amended) for z in Z])
    act = np.array([ie(int(z), 1) for z in Z])
    rho = spearman(pred, act)
    rel = np.abs(pred - act) / act
    print(f"Spearman rank correlation: {rho:.3f}; median relative error {np.median(rel):.0%}; worst {rel.max():.0%} at Z = {int(Z[rel.argmax()])}")
    sign_pred = [predict_ie1(z + 1, amended) < predict_ie1(z, amended) for z in range(1, 54)]
    sign_rule = [predicted_drop(z) for z in range(1, 54)]
    sign_act = [ie(z + 1, 1) < ie(z, 1) for z in range(1, 54)]
    a1 = np.mean([p == a for p, a in zip(sign_pred, sign_act)])
    a2 = np.mean([p == a for p, a in zip(sign_rule, sign_act)])
    print(f"sign-of-change accuracy on 53 transitions: Slater {a1:.0%}, iter-6 filling rule {a2:.0%}")
    ok = rho >= 0.9 and a1 >= 0.8 and a1 > a2
    print(f"7T1 {'PASS' if ok else 'FAIL'}")


def t2():
    section("7T2 - pooled sign test, IE_k for k = 1..6")
    tot = hit = 0
    pred_all, act_all = [], []
    for k in range(1, 7):
        for Z in range(k, 54):
            a, b = ie(Z, k), ie(Z + 1, k)
            if a is None or b is None:
                continue
            pred_all.append(predicted_drop(Z - k + 1))
            act_all.append(b < a)
    n = len(act_all)
    acc = np.mean(np.array(pred_all) == np.array(act_all))
    rate = np.mean(pred_all)
    base = [np.mean((RNG.random(n) < rate) == np.array(act_all)) for _ in range(5000)]
    print(f"{n} transitions; actual drops {sum(act_all)}, predicted {sum(pred_all)}; accuracy {acc:.0%}")
    print(f"baseline mean {np.mean(base):.0%}, 95th percentile {np.percentile(base, 95):.0%}")
    print(f"7T2 {'PASS' if acc >= 0.8 and acc > np.percentile(base, 95) else 'FAIL'}")
    for k in range(1, 7):
        p = [];  a = []
        for Z in range(k, 54):
            x, y = ie(Z, k), ie(Z + 1, k)
            if x is None or y is None:
                continue
            p.append(predicted_drop(Z - k + 1)); a.append(y < x)
        print(f"  k = {k}: {len(a)} transitions, accuracy {np.mean(np.array(p) == np.array(a)):.0%}")


def t3():
    section("7T3 - configurations where Madelung order differs from experiment, Z <= 54")
    rows = [("Cr", 24, "3d4 4s2", "3d5 4s1"), ("Cu", 29, "3d9 4s2", "3d10 4s1"),
            ("Nb", 41, "4d3 5s2", "4d4 5s1"), ("Mo", 42, "4d4 5s2", "4d5 5s1"),
            ("Ru", 44, "4d6 5s2", "4d7 5s1"), ("Rh", 45, "4d7 5s2", "4d8 5s1"),
            ("Pd", 46, "4d8 5s2", "4d10 5s0"), ("Ag", 47, "4d9 5s2", "4d10 5s1")]
    print(f"{'El':<4}{'Z':>3}  {'Madelung':<10}{'real':<10}  half/full-shell reached by the move")
    for el, z, m, r in rows:
        d = int(r.split()[0][2:])
        print(f"{el:<4}{z:>3}  {m:<10}{r:<10}  d{d} ({'half-filled' if d == 5 else 'filled' if d == 10 else 'neither'})")
    print("8 exceptions; the move s -> d reaches a half-filled or filled d in 4 (Cr, Mo, Cu, Ag, Pd = 5 incl. Pd);")
    print("it reaches neither in Nb, Ru, Rh. A stabilisation rule explains 5 of 8; the other 3 need a different cause.")


if __name__ == "__main__":
    t1(); t1(amended=True); t2(); t3()
