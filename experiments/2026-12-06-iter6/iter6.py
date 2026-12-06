"""Iteration 6: frozen ionisation-drop rule on Z = 37..54 (6S2) and on the second ionisation energy (6S3)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from seed.atlas import shells

RNG = np.random.default_rng(20261211)
DATA = json.loads((Path(__file__).resolve().parents[2] / "data/ionization/ionization-energies.json").read_text(encoding="utf-8"))["elements"]


def ie(Z, k):
    return DATA[str(Z)]["kJ_per_mol"][str(k)]


def predicted_drop(n_electrons):
    a = {(n, l): k for n, l, k in shells.madelung_fill(n_electrons)}
    b = {(n, l): k for n, l, k in shells.madelung_fill(n_electrons + 1)}
    new = [key for key in b if b[key] != a.get(key, 0)][0]
    if new not in a:
        return True
    g = 2 * new[1] + 1
    return g > 1 and b[new] == g + 1


def evaluate(name, transitions, actual, pred, gate=0.8):
    hit = sum(a == p for a, p in zip(actual, pred))
    rate = sum(pred) / len(pred)
    accs = [np.mean((RNG.random(len(actual)) < rate) == np.array(actual)) for _ in range(20000)]
    p95 = np.percentile(accs, 95)
    print(f"{name}: {len(actual)} transitions, actual drops {sum(actual)}, predicted {sum(pred)}")
    print(f"  accuracy {hit}/{len(actual)} = {hit / len(actual):.0%}; baseline mean {np.mean(accs):.0%}, 95th pct {p95:.0%}")
    for t, a, p in zip(transitions, actual, pred):
        if a != p:
            print(f"    Z {t} -> {t + 1}: actual drop {a}, predicted {p}")
    ok = hit / len(actual) >= gate and hit / len(actual) > p95
    print(f"  {'PASS' if ok else 'FAIL'}")


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


if __name__ == "__main__":
    section("6S2 - frozen rule, first ionisation energy, Z = 36..53 -> 37..54")
    tr = list(range(36, 54))
    evaluate("first IE, held out", tr, [ie(Z + 1, 1) < ie(Z, 1) for Z in tr], [predicted_drop(Z) for Z in tr])
    section("6S2b - same rule on the earlier atoms, Z = 1..35, from the sourced table (for comparison; rule was fitted here)")
    tr = list(range(1, 36))
    evaluate("first IE, Z <= 36", tr, [ie(Z + 1, 1) < ie(Z, 1) for Z in tr], [predicted_drop(Z) for Z in tr])
    section("6S3 - second ionisation energy, Z = 3..35 -> 4..36 (electron count Z-1)")
    tr = list(range(3, 36))
    evaluate("second IE", tr, [ie(Z + 1, 2) < ie(Z, 2) for Z in tr], [predicted_drop(Z - 1) for Z in tr])
