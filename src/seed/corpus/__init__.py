"""The equation corpus.

Domain modules each expose an ``EQUATIONS`` list. ``load()`` assembles them
into a single :class:`~seed.equations.Corpus` and validates every entry's
dimensions, regime, and source.

The target corpus in the concept note is ~1000 equations. `extended` brings it
to about 170, all dimension-checked, scoped and sourced to "standard" (a
specific reference per entry is still owed, roadmap stage 3).
"""

from __future__ import annotations

from ..equations import Corpus
from . import electromagnetism, extended, gravitation, mechanics, quantum, thermodynamics

MODULES = (gravitation, electromagnetism, mechanics, quantum, thermodynamics, extended)


def load(strict: bool = True) -> Corpus:
    """Build the corpus. With ``strict``, raise on any validation problem."""
    corpus = Corpus()
    for module in MODULES:
        for eq in module.EQUATIONS:
            corpus.add(eq)
    problems = corpus.validate()
    if problems and strict:
        lines = "\n".join(f"  {eid}: {why}" for eid, why in problems)
        raise ValueError(f"corpus validation failed:\n{lines}")
    return corpus


__all__ = ["load", "MODULES"]
