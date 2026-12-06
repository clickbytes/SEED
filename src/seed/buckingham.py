"""Buckingham-Pi analysis: dimensionless groups from a set of quantities.

This is a *baseline* method, not a contribution of the project. Any claim of
new shared structure has to be compared against what plain dimensional
analysis already gives for free.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

import sympy as sp

from .symbols import REGISTRY, Registry


@dataclass(frozen=True, slots=True)
class PiGroup:
    """A dimensionless monomial: ``prod(name**exponent)``."""

    exponents: dict[str, Fraction]

    @property
    def expr(self) -> sp.Expr:
        out = sp.Integer(1)
        for name, exp in self.exponents.items():
            out *= REGISTRY[name].sym ** sp.Rational(exp.numerator, exp.denominator)
        return out

    def __str__(self) -> str:
        num = [(n, e) for n, e in self.exponents.items() if e > 0]
        den = [(n, -e) for n, e in self.exponents.items() if e < 0]

        def fmt(items):
            return "*".join(n if e == 1 else f"{n}^{e}" for n, e in items) or "1"

        return fmt(num) if not den else f"{fmt(num)} / ({fmt(den)})"


def dimension_matrix(names: list[str], registry: Registry = REGISTRY) -> sp.Matrix:
    """Rows: base dimensions. Columns: the given quantities."""
    cols = []
    for name in names:
        exps = registry[name].dimension.exponents
        cols.append([sp.Rational(e.numerator, e.denominator) for e in exps])
    return sp.Matrix(cols).T


def pi_groups(names: list[str], registry: Registry = REGISTRY) -> list[PiGroup]:
    """A basis of the dimensionless monomials over ``names``.

    The count is the Buckingham-Pi prediction: ``len(names) - rank(matrix)``.
    The basis itself is not unique; it is whatever sympy's nullspace returns,
    rationalised to integer exponents where possible.
    """
    matrix = dimension_matrix(names, registry)
    groups = []
    for vector in matrix.nullspace():
        denominators = [sp.Rational(v).q for v in vector]
        scale = sp.ilcm(*denominators) if denominators else 1
        scaled = [sp.Rational(v) * scale for v in vector]
        exps = {
            name: Fraction(int(sp.Rational(v).p), int(sp.Rational(v).q))
            for name, v in zip(names, scaled)
            if v != 0
        }
        groups.append(PiGroup(exps))
    return groups


def expected_group_count(names: list[str], registry: Registry = REGISTRY) -> int:
    matrix = dimension_matrix(names, registry)
    return len(names) - matrix.rank()
