"""Iteration 5: 5R1 ionisation-energy drops from the filling operator, 5R2 Woods-Saxon with three parameters."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

from seed.atlas import shells

RNG = np.random.default_rng(20261210)

# first ionisation energies, eV, Z = 1..36; recalled from standard tables, NOT yet verified against a source
IE = [13.598, 24.587, 5.392, 9.323, 8.298, 11.260, 14.534, 13.618, 17.423, 21.565,
      5.139, 7.646, 5.986, 8.152, 10.487, 10.360, 12.968, 15.760, 4.341, 6.113,
      6.561, 6.828, 6.746, 6.767, 7.434, 7.902, 7.881, 7.640, 7.726, 9.394,
      5.999, 7.900, 9.789, 9.752, 11.814, 14.000]


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def predicted_drop(Z, s_pairing=True):
    a = {(n, l): k for n, l, k in shells.madelung_fill(Z)}
    b = {(n, l): k for n, l, k in shells.madelung_fill(Z + 1)}
    new = [key for key in b if b[key] != a.get(key, 0)][0]
    if new not in a:
        return True                                 # starts a new subshell
    g = 2 * new[1] + 1
    if g == 1 and not s_pairing:
        return False
    return b[new] == g + 1                           # first paired electron in the subshell


def r1():
    section("5R1 - ionisation-energy drops predicted by the filling operator (no parameters)")
    actual = [IE[Z] < IE[Z - 1] for Z in range(1, 36)]   # Z -> Z+1, Z = 1..35
    pred = [predicted_drop(Z) for Z in range(1, 36)]
    hit = sum(a == p for a, p in zip(actual, pred))
    tp = sum(a and p for a, p in zip(actual, pred))
    fn = sum(a and not p for a, p in zip(actual, pred))
    fp = sum((not a) and p for a, p in zip(actual, pred))
    print(f"transitions: {len(actual)}; actual drops: {sum(actual)}; predicted drops: {sum(pred)}")
    print(f"accuracy {hit}/{len(actual)} = {hit / len(actual):.0%}; true drops found {tp}, missed {fn}, false drops {fp}")
    for Z, (a, p) in enumerate(zip(actual, pred), start=1):
        if a != p:
            print(f"  Z {Z:>2} -> {Z + 1:>2}  {shells.SYMS[Z - 1]:>2} -> {shells.SYMS[Z]:<2}  actual drop {a}, predicted drop {p}")
    rate = sum(pred) / len(pred)
    accs = []
    for _ in range(20000):
        guess = RNG.random(len(actual)) < rate
        accs.append(np.mean(guess == np.array(actual)))
    print(f"baseline (random drops, same rate {rate:.0%}): mean accuracy {np.mean(accs):.0%}, 95th percentile {np.percentile(accs, 95):.0%}")
    ok = hit / len(actual) >= 0.85 and hit / len(actual) > np.percentile(accs, 95)
    print(f"5R1 {'PASS' if ok else 'FAIL'}")
    pred2 = [predicted_drop(Z, s_pairing=False) for Z in range(1, 36)]
    hit2 = sum(a == p for a, p in zip(actual, pred2))
    print(f"\nPOST HOC variant (pairing counts only in subshells with g > 1; chosen after seeing the errors):"
          f" accuracy {hit2}/35 = {hit2 / 35:.0%}. Not an independent test.")


def r2():
    section("5R2 - Woods-Saxon with three scanned parameters")
    spec = importlib.util.spec_from_file_location("iter4", Path(__file__).parents[1] / "2026-12-06-iter4" / "iter4.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    target = set(shells.REAL_MAGIC)
    exact, best = [], (-9, None, None)
    for r0 in (1.20, 1.27, 1.30):
        for a in (0.60, 0.67, 0.70):
            for C in np.linspace(0, 40, 21):
                lv = m.ws_levels(float(C), r0=r0, a=a)
                cum, gaps = 0, []
                for (e1, d1), (e2, _) in zip(lv, lv[1:]):
                    cum += d1
                    gaps.append((e2 - e1, cum))
                med = float(np.median([g for g, _ in gaps]))
                cl = {n for g, n in gaps if g >= 3 * med}
                sc = len(cl & target) - 0.5 * len(cl - target)
                if cl == target:
                    exact.append((r0, a, float(C)))
                if sc > best[0]:
                    best = (sc, (r0, a, float(C)), sorted(cl))
    print(f"scanned {3 * 3 * 21} parameter points; exact set at {exact if exact else 'none'}")
    print(f"best (r0, a, C) = {best[1]}: {best[2]}")
    print(f"5R2 {'PASS' if exact else 'FAIL'}")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("r1", r1), ("r2", r2)):
        if w in (name, "all"):
            fn()
