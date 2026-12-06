"""Corpus equation records.

An :class:`Equation` is a *typed, scoped* record, not just a formula:
it carries the regime in which it holds, its source, and whether it is an
exact relation, an approximation, or a definition. The distinction matters
for every metric in :mod:`seed.metrics` -- a definition that is re-derived
is not a discovery.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable, Iterator

import sympy as sp

from .dimcheck import dimension_of, is_consistent
from .dimensions import Dimension
from .symbols import REGISTRY, Registry


class Kind(str, Enum):
    """What sort of statement the record is."""

    LAW = "law"                  # a physical law in its own regime
    SOLUTION = "solution"        # a solution / special case of a law
    DEFINITION = "definition"    # a definition; re-deriving it proves nothing
    APPROXIMATION = "approx"     # valid only in a stated limit
    IDENTITY = "identity"        # pure mathematics


@dataclass(frozen=True, slots=True)
class Equation:
    """One corpus entry: ``lhs = rhs``."""

    eid: str
    name: str
    domain: str
    lhs: sp.Expr
    rhs: sp.Expr
    kind: Kind = Kind.LAW
    #: regime of validity in words; mandatory, and deliberately blunt
    regime: str = ""
    source: str = ""
    notes: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)

    # -- derived views --------------------------------------------------
    @property
    def expr(self) -> sp.Expr:
        """Residual form ``lhs - rhs``, which vanishes on shell."""
        return sp.sympify(self.lhs) - sp.sympify(self.rhs)

    @property
    def free_names(self) -> frozenset[str]:
        return frozenset(s.name for s in self.expr.free_symbols)

    def dimension(self, registry: Registry = REGISTRY) -> Dimension:
        return dimension_of(self.lhs, registry)

    def check(self, registry: Registry = REGISTRY) -> tuple[bool, str]:
        ok, why = is_consistent(self.lhs, self.rhs, registry)
        if not ok:
            return ok, why
        if not self.regime:
            return False, "empty regime: every entry must state where it holds"
        if not self.source:
            return False, "empty source"
        return True, ""

    def __str__(self) -> str:
        return f"{self.eid}: {sp.sstr(self.lhs)} = {sp.sstr(self.rhs)}"


class Corpus:
    """An ordered, name-checked collection of equations."""

    def __init__(self, equations: Iterable[Equation] = (), registry: Registry = REGISTRY) -> None:
        self.registry = registry
        self._items: dict[str, Equation] = {}
        for eq in equations:
            self.add(eq)

    def add(self, eq: Equation) -> Equation:
        if eq.eid in self._items:
            raise ValueError(f"duplicate equation id {eq.eid!r}")
        self._items[eq.eid] = eq
        return eq

    def __getitem__(self, eid: str) -> Equation:
        return self._items[eid]

    def __iter__(self) -> Iterator[Equation]:
        return iter(self._items.values())

    def __len__(self) -> int:
        return len(self._items)

    def domains(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for eq in self:
            out[eq.domain] = out.get(eq.domain, 0) + 1
        return dict(sorted(out.items()))

    def by_domain(self, domain: str) -> list[Equation]:
        return [eq for eq in self if eq.domain == domain]

    def of_kind(self, *kinds: Kind) -> list[Equation]:
        return [eq for eq in self if eq.kind in kinds]

    def validate(self) -> list[tuple[str, str]]:
        """Return ``(eid, problem)`` for every entry that fails its checks."""
        problems = []
        for eq in self:
            ok, why = eq.check(self.registry)
            if not ok:
                problems.append((eq.eid, why))
        return problems
