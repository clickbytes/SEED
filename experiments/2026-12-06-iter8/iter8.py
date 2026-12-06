"""Iteration 8: 8U2 rows 6-7 ionisation drops, 8U3 meter recall curve, 8U5 unique-shape exponent shares."""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

import numpy as np

from seed import analogy, meter
from seed.corpus import load
from seed.atlas import shells

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "data/ionization/ionization-energies.json").read_text(encoding="utf-8"))["elements"]
RNG = np.random.default_rng(20261213)


def ie(Z, k):
    return DATA[str(Z)]["kJ_per_mol"][str(k)]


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


def u2():
    section("8U2 - frozen rule, IE1, Z = 54..85 -> 55..86")
    tr = list(range(54, 86))
    act = [ie(Z + 1, 1) < ie(Z, 1) for Z in tr]
    pred = [predicted_drop(Z) for Z in tr]
    hit = sum(a == p for a, p in zip(act, pred))
    rate = sum(pred) / len(pred)
    base = [np.mean((RNG.random(len(act)) < rate) == np.array(act)) for _ in range(20000)]
    print(f"{len(tr)} transitions; actual drops {sum(act)}, predicted {sum(pred)}; accuracy {hit}/{len(tr)} = {hit / len(tr):.0%}")
    print(f"baseline mean {np.mean(base):.0%}, 95th percentile {np.percentile(base, 95):.0%}")
    for Z, a, p in zip(tr, act, pred):
        if a != p:
            print(f"  Z {Z} -> {Z + 1}: actual drop {a}, predicted {p}")
    ok = hit / len(tr) >= 0.8 and hit / len(tr) > np.percentile(base, 95)
    print(f"8U2 {'PASS' if ok else 'FAIL'}")


def u3():
    section("8U3 - recall curve of the numerology meter")
    lv3 = meter.enumerate_levels([1.0], 3)
    flat = [(v, e) for k in (3,) for v, e in lv3[k] if 0.3 < v < 300]
    rnd = random.Random(8)
    planted = rnd.sample(flat, 20)
    us = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]
    random_targets = [math.exp(rnd.uniform(math.log(0.3), math.log(300))) for _ in range(40)]
    measured = {u: [(v * (1 + u * rnd.gauss(0, 1)), e, v) for v, e in planted] for u in us}
    all_targets = [m for u in us for m, _, _ in measured[u]] + random_targets
    levels = meter.enumerate_levels(all_targets, 4)
    print(f"levels enumerated: " + ", ".join(f"{k}: {len(v)}" for k, v in levels.items()))
    print(f"\n{'u':>8}{'detection (p<.05)':>20}{'formula recovered':>20}{'false alarms':>16}")
    for u in us:
        det = rec = 0
        for m, expr, true_v in measured[u]:
            cal = meter.calibrate(m, u, levels, n_null=1000)
            det += cal.corrected_p < 0.05
            rec += any(abs(v - true_v) / true_v < 1e-9 for _, v, _ in cal.closest[:3] for _ in [0]) if False else any(
                abs(eval_v - true_v) / true_v < 1e-9 for eval_v in [c[1] for c in cal.closest])
        fa = 0
        for t in random_targets:
            fa += meter.calibrate(t, u, levels, n_null=1000).corrected_p < 0.05
        print(f"{u:>8.0e}{det / len(planted):>20.0%}{rec / len(planted):>20.0%}{fa / len(random_targets):>16.1%}")
    print("\n'formula recovered' = the planted value is among the five closest enumerated values.")


def u5():
    section("8U5 - exponent shares counting each distinct skeleton once")
    seen, exps = set(), []
    for eq in load():
        f = analogy.power_form(eq)
        if not f:
            continue
        key = f[1]
        if key in seen:
            continue
        seen.add(key)
        exps.extend(f[1])
    ones = np.mean([abs(e) == 1 for e in exps])
    ih = np.mean([(2 * e).denominator == 1 for e in exps])
    print(f"distinct exponent vectors: {len(seen)}; exponents {len(exps)}; +-1 share {ones:.1%}; integer/half-integer {ih:.1%}")
    print("(iter 4, matched null: +-1 40%, integer/half-integer 94%; corpus counting every equation: 72% / 98.5%)")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("u2", u2), ("u3", u3), ("u5", u5)):
        if w in (name, "all"):
            fn()
