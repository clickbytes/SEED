from __future__ import annotations
from collections import Counter
import numpy as np
from seed import feynman

def mat(e):
    return np.array([[float(x) for x in feynman.dim(w)] for n, w in feynman.ASSIGN[e["id"]].items() if n in e["variables"] or True])

def report(label, eqs):
    ranks, withI, withTh, withN = [], 0, 0, 0
    allrows = []
    for e in eqs:
        M = np.array([[float(x) for x in feynman.dim(w)] for n, w in feynman.ASSIGN[e["id"]].items()])
        ranks.append(int(np.linalg.matrix_rank(M)))
        cols = dict(zip(feynman.BASES, (M != 0).any(axis=0)))
        withI += cols["I"]; withTh += cols["Th"]; withN += cols["N"]
        allrows.append(M)
    G = np.vstack(allrows)
    print(f"{label}: {len(eqs)} formulas; per-formula rank {dict(sorted(Counter(ranks).items()))}; use I {withI}, Th {withTh}, N {withN}; global rank {np.linalg.matrix_rank(G)}")
    return ranks

eqs = feynman.load(); bonus = feynman.load_bonus()
report("SI (Feynman 100)", eqs)
report("Gaussian (bonus 20)", bonus)
# which classes use I, Th, N in the bonus set
used = Counter()
for e in bonus:
    for n, w in feynman.ASSIGN[e["id"]].items():
        v = dict(zip(feynman.BASES, feynman.dim(w)))
        if v["I"] or v["Th"] or v["N"]:
            used[w] += 1
print("bonus classes with I/Th/N exponents:", dict(used))
