"""Iteration 27: domain-balanced subsamples of the corpus, with the shuffled-domain control."""
from __future__ import annotations

import dataclasses
import random

import numpy as np

from seed import analogy
from seed.corpus import load
from seed.equations import Corpus

cp = load()
by = {}
for e in cp:
    by.setdefault(e.domain, []).append(e)
K = min(len(v) for v in by.values())
print(f"domains {len(by)}; per-domain size of the smallest: {K}")
rnd = random.Random(20261227)


def ratio(c):
    rep = analogy.analyse(c)
    cls = rep.power + rep.skeleton_classes + rep.inner_sums
    dom = {e.eid: e.domain for e in c}
    return (float(np.mean([len({dom[i] for i in k.equation_ids}) / len(k.equation_ids) for k in cls])) if cls else float("nan"),
            len(rep.cross_domain()), len(cls))


diff_n, diff_r, ncls = [], [], []
for _ in range(200):
    sub = [e for v in by.values() for e in rnd.sample(v, K)]
    c = Corpus(sub, cp.registry)
    r, n, k = ratio(c)
    labels = [e.domain for e in sub]
    sr, sn = [], []
    for _ in range(20):
        perm = labels[:]; rnd.shuffle(perm)
        shuf = Corpus([dataclasses.replace(e, domain=d) for e, d in zip(sub, perm)], cp.registry)
        a, b, _ = ratio(shuf)
        sr.append(a); sn.append(b)
    if np.isnan(r) or any(np.isnan(sr)):
        continue
    diff_n.append(n - np.mean(sn)); diff_r.append(r - np.mean(sr)); ncls.append(k)
diff_n, diff_r = np.array(diff_n), np.array(diff_r)
print(f"{len(diff_n)} usable subsamples; mean classes per subsample {np.mean(ncls):.1f}")
print(f"cross-domain count, real minus shuffled: mean {diff_n.mean():+.2f}, sd {diff_n.std():.2f}")
print(f"concentration ratio, real minus shuffled: mean {diff_r.mean():+.3f}, sd {diff_r.std():.3f}; share of subsamples with real below shuffled: {(diff_r < 0).mean():.0%}")
ok = abs(diff_n.mean()) <= 1 and diff_r.mean() > -diff_r.std()
print(f"prediction (count within 1, ratio not lower by more than 1 sd): {'confirmed' if ok else 'violated'}")
