"""Iteration 24: shuffled-domain null for the number of cross-domain analogy classes."""
from __future__ import annotations

import dataclasses

import numpy as np

from seed import analogy
from seed.corpus import load
from seed.equations import Corpus

cp = load()
eqs = list(cp)
real = len(analogy.analyse(cp).cross_domain())
print(f"real cross-domain classes: {real}; domains {len(cp.domains())}; sizes {dict(sorted((d, sum(e.domain == d for e in eqs)) for d in cp.domains()))}")
rng = np.random.default_rng(20261224)
labels = [e.domain for e in eqs]
counts = []
for _ in range(500):
    perm = rng.permutation(len(eqs))
    shuf = [dataclasses.replace(e, domain=labels[int(perm[i])]) for i, e in enumerate(eqs)]
    counts.append(len(analogy.analyse(Corpus(shuf, cp.registry)).cross_domain()))
counts = np.array(counts)
print(f"shuffled labels: mean {counts.mean():.1f}, sd {counts.std():.1f}, min {counts.min()}, max {counts.max()}, 95th percentile {np.percentile(counts, 95):.0f}")
print(f"share of shuffles with at least the real count: {(counts >= real).mean():.3f}")
print(f"real / null mean = {real / counts.mean():.2f}")

print("\nsecond statistic: mean number of distinct domains per class, relative to the class size")
def purity(corpus):
    rep = analogy.analyse(corpus)
    cls = rep.power + rep.skeleton_classes + rep.inner_sums
    dom = {e.eid: e.domain for e in corpus}
    ratios = [len({dom[i] for i in c.equation_ids}) / len(c.equation_ids) for c in cls]
    return float(np.mean(ratios)), len(cls)
r_real, ncls = purity(cp)
vals = []
for _ in range(200):
    perm = rng.permutation(len(eqs))
    shuf = [dataclasses.replace(e, domain=labels[int(perm[i])]) for i, e in enumerate(eqs)]
    vals.append(purity(Corpus(shuf, cp.registry))[0])
vals = np.array(vals)
print(f"{ncls} classes; real mean (distinct domains / members) = {r_real:.3f}; shuffled mean {vals.mean():.3f} sd {vals.std():.3f}; real is {(r_real - vals.mean()) / vals.std():+.1f} sd from the null")
print(f"share of shuffles with a ratio at most the real one (more domain-concentrated): {(vals <= r_real).mean():.3f}")
