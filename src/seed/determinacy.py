"""Determinacy: how much of an equation is already fixed by its units.

Buckingham: an equation among ``n`` quantities whose dimensions have rank
``r`` is a relation among ``k = n - r`` pure numbers.

* ``k == 1`` -> the whole law is "one dimensionless group equals a number";
  dimensional analysis writes it once you know which quantities matter.
* ``k >= 2`` and a monomial -> a power law with ``k - 1`` free exponents.
* otherwise -> a genuine function of dimensionless groups.

The *residue* of a corpus -- the pure numbers, free exponents and functions
that remain after units -- is what a compression claim has to be measured on.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

import sympy as sp

from .buckingham import dimension_matrix
from .equations import Corpus, Equation, Kind
from .symbols import REGISTRY


class DeterminacyClass(str, Enum):
    FIXED = "fixed"          # k == 1
    POWER = "power"          # k >= 2, monomial
    FUNCTION = "function"    # k >= 2, not a monomial
    TRIVIAL = "trivial"      # k == 0: no quantities relate


def is_monomial(expr: sp.Expr) -> bool:
    """A number times a product of rational powers of symbols."""
    for factor in sp.Mul.make_args(sp.sympify(expr)):
        base, exponent = factor.as_base_exp()
        if not exponent.is_Rational:
            return False
        if not (base.is_Symbol or base.is_number):
            return False
    return True


def pure_number(eq: Equation) -> sp.Expr:
    """Numeric coefficient of ``rhs / lhs`` (meaningful for monomial laws)."""
    ratio = sp.sympify(eq.rhs) / sp.sympify(eq.lhs)
    if not ratio.free_symbols:
        return sp.nsimplify(ratio)
    numeric, _ = ratio.as_independent(*ratio.free_symbols, as_Add=False)
    return sp.nsimplify(numeric)


@dataclass(frozen=True)
class Determinacy:
    eid: str
    kind: Kind
    quantities: int
    rank: int
    groups: int
    cls: DeterminacyClass
    number: sp.Expr | None


def analyse(eq: Equation, registry=REGISTRY) -> Determinacy:
    names = sorted(eq.free_names)
    rank = dimension_matrix(names, registry).rank() if names else 0
    k = len(names) - rank
    mono = is_monomial(sp.sympify(eq.lhs) / sp.sympify(eq.rhs))
    if k <= 0:
        cls = DeterminacyClass.TRIVIAL
    elif k == 1:
        cls = DeterminacyClass.FIXED
    elif mono:
        cls = DeterminacyClass.POWER
    else:
        cls = DeterminacyClass.FUNCTION
    number = pure_number(eq) if cls in (DeterminacyClass.FIXED, DeterminacyClass.POWER) else None
    return Determinacy(eq.eid, eq.kind, len(names), rank, k, cls, number)


@dataclass
class Report:
    entries: list[Determinacy] = field(default_factory=list)

    def of(self, cls: DeterminacyClass) -> list[Determinacy]:
        return [d for d in self.entries if d.cls is cls]

    def share(self, cls: DeterminacyClass) -> float:
        return 100.0 * len(self.of(cls)) / len(self.entries) if self.entries else 0.0

    def distinct_numbers(self) -> list[str]:
        return sorted({sp.sstr(d.number) for d in self.entries if d.number is not None})

    def soft_fixed(self) -> int:
        """Fixed entries that are definitions or identities."""
        return sum(d.kind in (Kind.DEFINITION, Kind.IDENTITY) for d in self.of(DeterminacyClass.FIXED))


def report(corpus: Corpus) -> Report:
    return Report([analyse(eq, corpus.registry) for eq in corpus])
