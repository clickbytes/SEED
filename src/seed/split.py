"""Frozen train / held-out split of the corpus.

Rule (v1): a whole domain is held out (``nuclear`` and ``fluids``: domains
added late, so nothing earlier was shaped by them), plus a fixed ~20% of the
remaining equations chosen by a stable hash of the equation id. The assignment
is a pure function of the id, so adding equations never reshuffles old ones.
The frozen result is in ``data/splits/corpus-split-v1.json`` and a test fails
if the function and the file disagree.
"""

from __future__ import annotations

import hashlib

from .equations import Corpus

HELD_OUT_DOMAINS = frozenset({"nuclear", "fluids"})
HASH_FRACTION = 5            # 1 in 5 of the remaining equations


def is_held_out(eid: str, domain: str) -> bool:
    if domain in HELD_OUT_DOMAINS:
        return True
    return int(hashlib.sha256(eid.encode()).hexdigest(), 16) % HASH_FRACTION == 0


def assign(corpus: Corpus) -> dict[str, str]:
    return {eq.eid: ("heldout" if is_held_out(eq.eid, eq.domain) else "train") for eq in corpus}


def partition(corpus: Corpus) -> tuple[Corpus, Corpus]:
    a = assign(corpus)
    train = Corpus([eq for eq in corpus if a[eq.eid] == "train"], corpus.registry)
    held = Corpus([eq for eq in corpus if a[eq.eid] == "heldout"], corpus.registry)
    return train, held
