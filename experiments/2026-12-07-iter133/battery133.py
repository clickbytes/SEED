"""Iteration 133, the run: real statistics of T2 and T3 on the corpora of Constantin et al., against the frozen nulls.

Reads nulls133.npz (sha256 printed by freeze133.py) and checks its hash before any real statistic.
Run: python battery133.py
"""
from __future__ import annotations

import hashlib
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import freeze133 as fz  # noqa: E402
import shape133 as sh  # noqa: E402

FROZEN = "f6521216fa09841f3dbcad74e5865f77fde031de4fd4a0532bd8602766907875"
sha = hashlib.sha256((HERE / "nulls133.npz").read_bytes()).hexdigest()
assert sha == FROZEN, sha
nul = np.load(HERE / "nulls133.npz")
print(f"frozen nulls verified (sha256 {sha[:16]}...)")

print("\nT2 shape-level transfer of the Feynman dictionary (not gated: power 0.75 below 0.80 for the pooled corpus)")
for name in ("Wiki", "Inflation", "pooled"):
    t = fz.trees(name) if name != "pooled" else fz.trees("Wiki") + fz.trees("Inflation")
    real = sh.apply(list(t), fz.ENT)
    v = nul["t2_" + name]; k = int((v >= real).sum())
    print(f"   {name:10s} nodes saved {real:4d}; null mean {v.mean():6.1f}, 99th {np.percentile(v, 99):5.1f}, max {v.max()}; draws at or above: {k} of {len(v)}; p = {(1 + k) / (len(v) + 1):.4f}")
    # secondary (a): share of the saving from the single most used entry
    used = Counter()
    for k2, (s, _, n, _) in enumerate(sorted(fz.ENT, key=lambda e: -e[2])):
        c = sum(1 for tr in t for x in sh.walk(tr) if x == s)
        if c:
            used[sh.show(s)] += c * (n - 1)
    if used:
        top, val = used.most_common(1)[0]
        print(f"      most saving entry: {top} ({val} of {sum(used.values())} nodes counted per entry before overlaps)")

print("\nT3 exact limit links within the pooled corpus (gated: power 0.86; gate: more links than the null maximum)")
POOL = fz.POOLED
links = fz.links([e for _, e in POOL], [i for i, _ in POOL])
v = nul["t3"]; mx = int(v.max()); k = int((v >= len(links)).sum())
print(f"   real links: {len(links)}; null (300 relabellings) distribution {dict(sorted(Counter(v.tolist()).items()))}, maximum {mx}")
print(f"   gate (links > {mx}): {'met' if len(links) > mx else 'not met'}; p = {(1 + k) / (len(v) + 1):.4f}")
print("   NOTE: the real count (2) was seen once before the freeze run (disclosed in the plan amendment)")
for l in links:
    print("     ", l)

print("\nSecondary (c), not gated: reverse transfer - dictionary learned on each new corpus applied to the 100 Feynman formulas")
feyn = [sh.tree(e) for e in fz.FEYN]
rng = random.Random(2026133)
for name in ("Wiki", "Inflation"):
    ent2, _ = sh.learn(fz.trees(name))
    rev = sh.apply(list(feyn), ent2)
    nr = [sh.apply(sh.shuffle_ops(feyn, rng), ent2) for _ in range(100)]
    print(f"   {name:10s} entries {len(ent2)}; nodes saved on the Feynman formulas {rev}; shuffled null mean {np.mean(nr):.1f}, 97.5th {np.percentile(nr, 97.5):.0f}")
