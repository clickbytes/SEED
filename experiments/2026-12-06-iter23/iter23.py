"""Iteration 23: frozen ionisation-sign rule on Z = 86..103 (actinides) with the iteration-6 rule."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from seed.atlas import shells

ROOT = Path(__file__).resolve().parents[2]
D = json.loads((ROOT / "data/ionization/ionization-energies.json").read_text(encoding="utf-8"))["elements"]
rng = np.random.default_rng(20261223)


def ie(Z):
    return D[str(Z)]["kJ_per_mol"].get("1")


def predicted_drop(N):
    a = {(n, l): k for n, l, k in shells.madelung_fill(N)}
    b = {(n, l): k for n, l, k in shells.madelung_fill(N + 1)}
    new = [key for key in b if b[key] != a.get(key, 0)][0]
    if new not in a:
        return True
    g = 2 * new[1] + 1
    return g > 1 and b[new] == g + 1


tr = [Z for Z in range(86, 104) if ie(Z) is not None and ie(Z + 1) is not None]
act = [ie(Z + 1) < ie(Z) for Z in tr]
pred = [predicted_drop(Z) for Z in tr]
hit = sum(a == p for a, p in zip(act, pred))
rate = sum(pred) / len(pred)
base = [np.mean((rng.random(len(act)) < rate) == np.array(act)) for _ in range(20000)]
print(f"{len(tr)} transitions (Z = {tr[0]}..{tr[-1]}); actual drops {sum(act)}, predicted {sum(pred)}; accuracy {hit}/{len(tr)} = {hit / len(tr):.0%}")
print(f"baseline mean {np.mean(base):.0%}, 95th percentile {np.percentile(base, 95):.0%}")
for Z, a, p in zip(tr, act, pred):
    if a != p:
        print(f"  Z {Z} -> {Z + 1}: actual drop {a}, predicted {p}")
print("23K2", "PASS" if hit / len(tr) >= 0.8 and hit / len(tr) > np.percentile(base, 95) else "FAIL")
