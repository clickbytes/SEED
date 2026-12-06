"""Iteration 54: shape-level dictionary of the Feynman formulas and transfer to the 20 bonus formulas."""
from __future__ import annotations

import random
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman


def tree(ex):
    if isinstance(ex, sp.Symbol):
        return ("S",)
    if not ex.args:
        return ("n", str(ex))
    kids = sorted((tree(a) for a in ex.args), key=repr)
    return (type(ex).__name__ + str(len(kids)), tuple(kids))


def nodes(t):
    return 1 if len(t) == 1 or t[0] == "n" else 1 + sum(nodes(k) for k in t[1])


def is_leaf(t):
    return len(t) == 1 or t[0] == "n"


def walk(t):
    yield t
    if not is_leaf(t):
        for k in t[1]:
            yield from walk(k)


def subst(t, target, repl):
    if t == target:
        return repl
    if is_leaf(t):
        return t
    return (t[0], tuple(subst(k, target, repl) for k in t[1]))


def learn(trees, min_size=4, max_entries=40):
    cur = list(trees); entries = []
    for i in range(max_entries):
        cnt = Counter(s for t in cur for s in walk(t) if not is_leaf(s))
        best = None
        for s, c in cnt.items():
            n = nodes(s)
            if c < 2 or n < min_size:
                continue
            gain = (n - 1) * (c - 1) - 1
            if best is None or gain > best[0]:
                best = (gain, s, c, n)
        if best is None or best[0] <= 0:
            break
        gain, s, c, n = best
        cur = [subst(t, s, (f"D{i}",)) for t in cur]
        entries.append((s, c, n, gain))
    return entries, cur


def apply(trees, entries):
    saved = 0; used = Counter()
    for k, (s, _, n, _) in enumerate(sorted(entries, key=lambda e: -e[2])):
        for i, t in enumerate(trees):
            c = sum(1 for x in walk(t) if x == s)
            if c:
                saved += c * (n - 1); used[k] += c
                trees[i] = subst(t, s, (f"E{k}",))
    return saved


def shuffle_ops(trees, rng):
    """Shuffle operator labels among internal nodes of equal arity across the whole corpus."""
    by_arity = {}
    for t in trees:
        for s in walk(t):
            if not is_leaf(s):
                by_arity.setdefault(len(s[1]), []).append(s[0])
    pools = {a: rng.sample(v, len(v)) for a, v in by_arity.items()}
    idx = Counter()

    def rebuild(t):
        if is_leaf(t):
            return t
        kids = tuple(rebuild(k) for k in t[1])
        a = len(kids); label = pools[a][idx[a]]; idx[a] += 1
        return (label, tuple(sorted(kids, key=repr)))
    return [rebuild(t) for t in trees]


def show(t):
    if t[0] == "S":
        return "S"
    if t[0] == "n":
        return t[1]
    return t[0] + "(" + ", ".join(show(k) for k in t[1]) + ")"


eq100 = [tree(e["expr"]) for e in feynman.load()]
eq20 = [tree(e["expr"]) for e in feynman.load_bonus()]
rng = random.Random(20261254)
ent, cur = learn(eq100)
total = sum(nodes(t) for t in eq100)
saved = total - sum(nodes(t) for t in cur) - sum(n for _, _, n, _ in ent)
print(f"shape-level dictionary on the 100: {len(ent)} entries; nodes {total} -> {total - saved} (saved {saved}, {saved / total:.1%})")
null = []
for _ in range(100):
    e2, c2 = learn(shuffle_ops(eq100, rng))
    null.append(total - sum(nodes(t) for t in c2) - sum(n for _, _, n, _ in e2))
null = np.array(null)
print(f"gate 1: null mean {null.mean():.0f}, 95% [{np.percentile(null, 2.5):.0f}, {np.percentile(null, 97.5):.0f}]; above 97.5th: {saved > np.percentile(null, 97.5)}")
print("top shape-level entries:")
for s, c, n, g in ent[:8]:
    print(f"  x{c}, {n} nodes: {show(s)}")
real_tr = apply(list(eq20), ent)
nt = np.array([apply(shuffle_ops(eq20, rng), ent) for _ in range(100)])
print(f"gate 2 transfer to the 20 ({sum(nodes(t) for t in eq20)} nodes): saved {real_tr}; shuffled null mean {nt.mean():.1f}, 95% [{np.percentile(nt, 2.5):.0f}, {np.percentile(nt, 97.5):.0f}]; above 97.5th: {real_tr > np.percentile(nt, 97.5)}")
for k, (s, c, n, g) in enumerate(sorted(ent, key=lambda e: -e[2])):
    hits = sum(1 for t in eq20 for x in walk(t) if x == s)
    if hits:
        print(f"  transfers x{hits}: {show(s)}")
