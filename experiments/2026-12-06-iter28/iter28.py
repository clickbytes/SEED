"""Iteration 28: shuffled-domain controls on the non-physics corpus."""
from __future__ import annotations

import dataclasses
import random

import numpy as np

from seed import analogy
from seed.corpus.other_sciences import combined
from seed.equations import Corpus

cp = combined()
consts = frozenset({"R_gas", "F_far", "k_B", "h"})


def stats(c):
    rep = analogy.analyse(c, constants=consts)
    cls = rep.power + rep.skeleton_classes + rep.inner_sums
    dom = {e.eid: e.domain for e in c}
    ratio = float(np.mean([len({dom[i] for i in k.equation_ids}) / len(k.equation_ids) for k in cls])) if cls else float("nan")
    return len(rep.cross_domain()), ratio, len(cls)


n, r, k = stats(cp)
print(f"{len(cp)} equations, {len(cp.domains())} domains; real: {k} classes, {n} cross-domain, concentration ratio {r:.3f}")
eqs = list(cp)
labels = [e.domain for e in eqs]
rnd = random.Random(20261228)
sn, sr = [], []
for _ in range(1000):
    perm = labels[:]; rnd.shuffle(perm)
    a, b, _ = stats(Corpus([dataclasses.replace(e, domain=d) for e, d in zip(eqs, perm)], cp.registry))
    sn.append(a); sr.append(b)
sn, sr = np.array(sn), np.array(sr)
print(f"shuffled: cross-domain mean {sn.mean():.2f} sd {sn.std():.2f}; ratio mean {np.nanmean(sr):.3f} sd {np.nanstd(sr):.3f}")
print(f"real count minus shuffled mean: {n - sn.mean():+.2f} ({(n - sn.mean()) / max(sn.std(), 1e-9):+.1f} sd); real ratio minus shuffled mean: {r - np.nanmean(sr):+.3f} ({(r - np.nanmean(sr)) / np.nanstd(sr):+.1f} sd)")
ok = abs(n - sn.mean()) <= max(sn.std(), 1e-9) and abs(r - np.nanmean(sr)) <= 2 * np.nanstd(sr)
print(f"prediction: {'confirmed' if ok else 'violated'}")
