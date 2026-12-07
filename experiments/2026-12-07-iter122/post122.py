"""Iteration 122, readings made AFTER the battery results were seen (post hoc, no gate).

P1: how much of the gated T2 saving (322 nodes) is one entry, the quotient of two quantities, and does anything transfer without it?
P2: how common the quotient shape is in the two sources (share of formulas that contain it).
"""
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import battery122 as b  # noqa: E402

feynman, tree, nodes, walk, learn, apply, shuffle_ops = b.feynman, b.tree, b.nodes, b.walk, b.learn, b.apply, b.shuffle_ops


def show(t):
    if len(t) == 1:
        return t[0]
    if t[0] == "n":
        return t[1]
    return t[0] + "(" + ", ".join(show(k) for k in t[1]) + ")"

parsed, _ = b.qudt_lists()
q_trees = [tree(r.rhs) for r in parsed]
f_trees = [tree(e["expr"]) for e in feynman.load()]
ent, _ = learn(f_trees)
quot = [e for e in ent if show(e[0]) == "Mul2(Pow2(S, -1), S)"]
rest = [e for e in ent if show(e[0]) != "Mul2(Pow2(S, -1), S)"]
rng = random.Random(b.SEED)
print("P1 (post hoc): the dictionary learned on the 100 Feynman formulas has", len(ent), "entries; the quotient entry is", len(quot))
full = apply(list(q_trees), ent)
only_q = apply(list(q_trees), quot)
no_q = apply(list(q_trees), rest)
print(f"   nodes saved on the 153 QUDT trees: all entries {full}; the quotient entry alone {only_q}; every other entry {no_q}")
null = np.array([apply(shuffle_ops(q_trees, rng), rest) for _ in range(100)])
print(f"   without the quotient entry: real {no_q}; null (100 operator shuffles) mean {null.mean():.1f}, 95% [{np.percentile(null, 2.5):.0f}, {np.percentile(null, 97.5):.0f}]; share of null at or above {np.mean(null >= no_q):.2f}")
uniq = list({repr(t): t for t in q_trees}.values())
nu = np.array([apply(shuffle_ops(uniq, rng), rest) for _ in range(100)])
ru = apply(list(uniq), rest)
print(f"   same, on the {len(uniq)} distinct trees: real {ru}; null mean {nu.mean():.1f}, 95% [{np.percentile(nu, 2.5):.0f}, {np.percentile(nu, 97.5):.0f}]; share of null at or above {np.mean(nu >= ru):.2f}")
q_shape = quot[0][0]
share = lambda trees: sum(1 for t in trees if any(x == q_shape for x in walk(t))) / len(trees)
print(f"P2 (post hoc): share of formulas that contain the quotient shape: QUDT {share(q_trees):.0%} of {len(q_trees)}; Feynman {share(f_trees):.0%} of {len(f_trees)}")
