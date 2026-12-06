"""Canonical forms and structural keys for expressions.

Two formulas that differ only by a rational factor, by inversion, or by a
rational power are *not* independent structures. Methodology rule 3 forbids
counting them separately, so every cross-equation comparison in this project
goes through :func:`shape_key`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

import sympy as sp


def canonical(expr: sp.Expr) -> sp.Expr:
    """A cheap, deterministic canonical form.

    Deliberately *not* :func:`sympy.simplify`: full simplification is slow and
    unstable across versions, which would make corpus-wide keys irreproducible.
    """
    expr = sp.sympify(expr)
    expr = sp.powsimp(sp.cancel(sp.together(expr)), combine="exp")
    return sp.nsimplify(expr, rational=True) if expr.is_number else expr


@dataclass(frozen=True, slots=True)
class Shape:
    """A structure stripped of rational coefficient, power and orientation."""

    expr: sp.Expr
    key: str

    def __str__(self) -> str:
        return sp.sstr(self.expr)


def _strip_coefficient(expr: sp.Expr) -> sp.Expr:
    """Drop a purely numeric multiplicative factor, rational or not (2, sqrt(2), pi)."""
    if not expr.free_symbols:
        return expr
    _numeric, symbolic = expr.as_independent(*expr.free_symbols, as_Add=False)
    return symbolic if symbolic != sp.Integer(1) else expr


def _pull_common_exponent(expr: sp.Expr) -> sp.Expr:
    """``sqrt(G)*sqrt(M)/sqrt(r)`` -> ``(G*M/r)**(1/2)``.

    Sympy distributes rational powers over products of positive symbols, which
    would otherwise hide a shared shape behind a distributed root. Neither
    ``powsimp`` nor ``radsimp`` undoes that, so do it explicitly.
    """
    if not isinstance(expr, sp.Mul):
        return expr
    pairs = []
    for factor in expr.args:
        base, exponent = factor.as_base_exp()
        if not exponent.is_Rational:
            return expr
        pairs.append((base, sp.Rational(exponent)))
    exponents = [abs(e) for _, e in pairs]
    if len(set(exponents)) == 0:
        return expr
    common = exponents[0]
    for e in exponents[1:]:
        common = sp.gcd(common, e)
    if common == 1 or common == 0:
        return expr
    inner = sp.Integer(1)
    for base, exponent in pairs:
        inner *= base ** (exponent / common)
    return sp.Pow(inner, common, evaluate=False)


def _strip_power(expr: sp.Expr) -> sp.Expr:
    while isinstance(expr, sp.Pow) and expr.exp.is_Rational and expr.exp != 1:
        expr = expr.base
    return expr


def _inverse(expr: sp.Expr) -> sp.Expr:
    return _strip_coefficient(_pull_common_exponent(sp.sympify(1 / expr)))


def _orient(expr: sp.Expr) -> sp.Expr:
    """Pick a canonical representative of ``{expr, 1/expr}``."""
    inverse = _inverse(expr)
    a, b = sp.srepr(expr), sp.srepr(inverse)
    return expr if a <= b else inverse


def shape(expr: sp.Expr) -> Shape:
    """Normalise ``expr`` to its structural shape."""
    e = sp.sympify(expr)
    e = _strip_coefficient(e)
    e = _pull_common_exponent(e)
    e = _strip_power(e)
    e = _strip_coefficient(e)
    e = _orient(e)
    return Shape(expr=e, key=sp.srepr(e))


def shape_key(expr: sp.Expr) -> str:
    return shape(expr).key


def subexpressions(expr: sp.Expr, min_symbols: int = 2) -> Iterator[sp.Expr]:
    """Yield every subexpression with at least ``min_symbols`` free symbols.

    Numbers, bare symbols and whole-expression duplicates of a single symbol
    are skipped: they carry no structure worth sharing.
    """
    expr = sp.sympify(expr)
    stack = [expr]
    seen: set[str] = set()
    while stack:
        node = stack.pop()
        stack.extend(a for a in node.args if isinstance(a, sp.Expr))
        if node.is_number or isinstance(node, sp.Symbol):
            continue
        if len(node.free_symbols) < min_symbols:
            continue
        rep = sp.srepr(node)
        if rep in seen:
            continue
        seen.add(rep)
        yield node


def node_count(expr: sp.Expr) -> int:
    """Number of nodes in the expression tree (the cost unit for MDL)."""
    expr = sp.sympify(expr)
    if not expr.args:
        return 1
    return 1 + sum(node_count(a) for a in expr.args if isinstance(a, sp.Expr))
