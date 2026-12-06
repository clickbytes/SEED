"""Iteration 13: Koide-type Q for quark triples, with the chance of passing at that precision."""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
D = json.loads((ROOT / "data/quarks/quark-masses.json").read_text(encoding="utf-8"))["masses"]
rng = np.random.default_rng(20261215)
N = 200_000


def draw(q):
    z = rng.standard_normal(N)
    return D[q]["value"] + np.where(z >= 0, z * D[q]["plus"], z * D[q]["minus"])


def Q(a, b, c):
    return (a + b + c) / (np.sqrt(a) + np.sqrt(b) + np.sqrt(c)) ** 2


print(f"{'triple':<10}{'Q (median)':>12}{'sigma_Q':>10}{'(Q-2/3)/sigma':>16}{'verdict':>10}{'chance of passing':>22}")
for tri in [("u", "c", "t"), ("d", "s", "b"), ("c", "b", "t"), ("s", "c", "b")]:
    m = [draw(q) for q in tri]
    q = Q(*m)
    med, sig = float(np.median(q)), float(np.std(q))
    dev = (med - 2 / 3) / sig
    # power: random triples with log-uniform masses within each quark's central +-3 sigma range, same band around 2/3
    lo = [D[x]["value"] - 3 * D[x]["minus"] for x in tri]
    hi = [D[x]["value"] + 3 * D[x]["plus"] for x in tri]
    r = [np.exp(rng.uniform(math.log(max(a, 1e-3)), math.log(b), N)) for a, b in zip(lo, hi)]
    # the random triples are drawn from each quark's own plausible range, so the band is a fair comparison
    qr = Q(*r)
    chance = float(np.mean(np.abs(qr - 2 / 3) <= 3 * sig))
    print(f"{''.join(tri):<10}{med:>12.4f}{sig:>10.4f}{dev:>16.2f}{'pass' if abs(dev) <= 3 else 'fail':>10}{chance:>21.1%}")
print("\nchance of passing = share of random triples (each mass log-uniform over its own +-3 sigma range) whose Q falls in 2/3 +- 3 sigma_Q;")
print("a pass is evidence only if that share is below 5%.")


print("\nAMENDED power (the registered definition conditions on the observed masses, so it is almost 100% for any triple near 2/3 and says nothing):")
print("random triples with each mass log-uniform within a factor F of its central value; share with Q in 2/3 +- 3 sigma_Q")
for F in (3, 10):
    out = []
    for tri in [("u", "c", "t"), ("d", "s", "b"), ("c", "b", "t"), ("s", "c", "b")]:
        m = [draw(q) for q in tri]
        sig = float(np.std(Q(*m)))
        r = [np.exp(rng.uniform(math.log(D[x]["value"] / F), math.log(D[x]["value"] * F), N)) for x in tri]
        out.append((''.join(tri), float(np.mean(np.abs(Q(*r) - 2 / 3) <= 3 * sig))))
    print(f"  F = {F:>2}: " + ", ".join(f"{n} {c:.1%}" for n, c in out))
print("look-elsewhere for four triples tested: multiply by 4 (upper bound for the cbt pass).")
