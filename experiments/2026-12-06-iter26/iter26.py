"""Iteration 26: per-class shuffled-domain p-values."""
from __future__ import annotations

import numpy as np

from seed import analogy
from seed.corpus import load

cp = load()
rep = analogy.analyse(cp)
classes = rep.power + rep.skeleton_classes + rep.inner_sums
dom = {e.eid: e.domain for e in cp}
ids = list(dom)
labels = np.array([dom[i] for i in ids])
index = {i: k for k, i in enumerate(ids)}
rng = np.random.default_rng(20261226)
M = 2000
obs = [len({dom[i] for i in c.equation_ids}) for c in classes]
count_le = np.zeros(len(classes))
for _ in range(M):
    perm = labels[rng.permutation(len(labels))]
    for j, c in enumerate(classes):
        d = len({perm[index[i]] for i in c.equation_ids})
        count_le[j] += d <= obs[j]
p = (count_le + 1) / (M + 1)
rows = sorted(zip(p, [c.label for c in classes], [len(c.equation_ids) for c in classes], obs, [c.equation_ids for c in classes]))
print(f"{'p':>7}  {'members':>7}  {'domains':>7}  class")
for pv, lab, n, d, members in rows:
    print(f"{pv:7.4f}  {n:>7}  {d:>7}  {lab}")
sig = [r for r in rows if r[0] < 0.05]
bonf = [r for r in rows if r[0] < 0.05 / len(classes)]
print(f"\nclasses with p < 0.05: {len(sig)} of {len(classes)}; with p < 0.05/{len(classes)}: {len(bonf)}")
print(f"prediction (at least 3 with p < 0.05): {'confirmed' if len(sig) >= 3 else 'violated'}")
