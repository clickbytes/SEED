"""Dimensional analysis of sympy expressions against the symbol registry."""

from __future__ import annotations

from fractions import Fraction

import sympy as sp

from .dimensions import DIMENSIONLESS, Dimension
from .symbols import Registry


class DimensionError(ValueError):
    """Raised when an expression is not dimensionally consistent."""


#: sympy functions whose argument and result must both be dimensionless
TRANSCENDENTAL = (sp.exp, sp.log, sp.sin, sp.cos, sp.tan, sp.sinh, sp.cosh, sp.tanh,
                  sp.asin, sp.acos, sp.atan)


def dimension_of(expr: sp.Expr, registry: Registry) -> Dimension:
    """Dimension of ``expr``, or raise :class:`DimensionError`."""
    expr = sp.sympify(expr)

    if expr.is_number:
        return DIMENSIONLESS

    if isinstance(expr, sp.Symbol):
        name = expr.name
        if name not in registry:
            raise DimensionError(f"symbol {name!r} is not registered")
        return registry[name].dimension

    if isinstance(expr, sp.Add):
        dims = [dimension_of(t, registry) for t in expr.args]
        first = dims[0]
        for term, d in zip(expr.args, dims):
            if d != first:
                raise DimensionError(
                    f"inconsistent sum: [{d}] vs [{first}] in term {term}"
                )
        return first

    if isinstance(expr, sp.Mul):
        out = DIMENSIONLESS
        for factor in expr.args:
            out = out * dimension_of(factor, registry)
        return out

    if isinstance(expr, sp.Pow):
        base, exponent = expr.args
        base_dim = dimension_of(base, registry)
        if base_dim.is_dimensionless:
            # dimensionless base: the exponent must also be dimensionless
            if not dimension_of(exponent, registry).is_dimensionless:
                raise DimensionError(f"dimensional exponent in {expr}")
            return DIMENSIONLESS
        if not exponent.is_Rational:
            raise DimensionError(
                f"non-rational exponent {exponent} on dimensional base {base}"
            )
        return base_dim ** Fraction(int(exponent.p), int(exponent.q))

    if isinstance(expr, TRANSCENDENTAL):
        for arg in expr.args:
            d = dimension_of(arg, registry)
            if not d.is_dimensionless:
                raise DimensionError(
                    f"{type(expr).__name__} of dimensional argument [{d}]: {arg}"
                )
        return DIMENSIONLESS

    if isinstance(expr, sp.Abs):
        return dimension_of(expr.args[0], registry)

    raise DimensionError(f"cannot assign a dimension to {type(expr).__name__}: {expr}")


def is_consistent(lhs: sp.Expr, rhs: sp.Expr, registry: Registry) -> tuple[bool, str]:
    """Check that both sides of an equation carry the same dimension."""
    try:
        left = dimension_of(lhs, registry)
        right = dimension_of(rhs, registry)
    except DimensionError as exc:
        return False, str(exc)
    if left != right:
        return False, f"lhs [{left}] != rhs [{right}]"
    return True, ""
