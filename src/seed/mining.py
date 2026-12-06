"""Mining shared sub-structure across the corpus.

What this does: find expression shapes that recur in many equations, after
coefficients, rational powers and inversion have been normalised away
(:mod:`seed.canonical`).

What this does *not* do: tell you that a recurring shape means anything
physical. A shape shared by eight equations may be a shared mechanism, a
shared approximation, a definition used eight times, or an artefact of how
the corpus was written. :mod:`seed.metrics` measures whether naming it
actually buys anything; the interpretation stays with the researcher.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

import sympy as sp

from .canonical import node_count, shape, subexpressions
from .equations import Corpus, Equation, Kind


@dataclass
class Candidate:
    """A recurring shape, with where it was found."""

    key: str
    expr: sp.Expr
    equation_ids: list[str] = field(default_factory=list)
    occurrences: int = 0
    #: one representative instance per equation, as written there
    instances: dict[str, sp.Expr] = field(default_factory=dict)

    @property
    def spread(self) -> int:
        """Number of distinct equations the shape appears in."""
        return len(self.equation_ids)

    @property
    def size(self) -> int:
        return node_count(self.expr)

    @property
    def domains(self) -> set[str]:
        return set(self._domains)

    _domains: list[str] = field(default_factory=list)

    @property
    def score(self) -> float:
        """Heuristic ranking: breadth first, then cross-domain reach, then size.

        A shape that spans several domains is more interesting than one that
        recurs inside a single family of textbook rearrangements. The score is
        a search heuristic only; it is not evidence.
        """
        if self.spread < 2:
            return 0.0
        return (self.spread - 1) * (1 + 0.5 * (len(self.domains) - 1)) * (self.size ** 0.5)

    def __str__(self) -> str:
        return f"{sp.sstr(self.expr)}  [{self.spread} eqs, {len(self.domains)} domains]"


def mine(
    corpus: Corpus,
    min_spread: int = 2,
    min_symbols: int = 2,
    exclude_kinds: tuple[Kind, ...] = (),
) -> list[Candidate]:
    """Rank recurring shapes in ``corpus``, most promising first."""
    found: dict[str, Candidate] = {}

    for eq in corpus:
        if eq.kind in exclude_kinds:
            continue
        for node in _nodes(eq):
            sh = shape(node)
            cand = found.get(sh.key)
            if cand is None:
                cand = found[sh.key] = Candidate(key=sh.key, expr=sh.expr)
            cand.occurrences += 1
            if eq.eid not in cand.instances:
                cand.equation_ids.append(eq.eid)
                cand.instances[eq.eid] = node
                cand._domains.append(eq.domain)

    out = [c for c in found.values() if c.spread >= min_spread]
    out.sort(key=lambda c: (-c.score, -c.spread, c.size))
    return out


def _nodes(eq: Equation):
    for side in (eq.lhs, eq.rhs):
        yield from subexpressions(side)


def group_by_shape(corpus: Corpus) -> dict[str, list[str]]:
    """Whole-equation shapes -> equation ids.

    Two entries landing in the same bucket are algebraic rearrangements of one
    statement. Methodology rule 3: they must not be counted as two laws.
    """
    buckets: dict[str, list[str]] = defaultdict(list)
    for eq in corpus:
        buckets[shape(eq.expr).key].append(eq.eid)
    return {k: v for k, v in buckets.items() if len(v) > 1}
