"""Helper for corpus modules: pull sympy symbols out of the registry."""

from __future__ import annotations

import sympy as sp

from ..symbols import REGISTRY


def syms(names: str) -> tuple[sp.Symbol, ...]:
    """``syms("c G M r")`` -> registry-backed sympy symbols, in order."""
    return tuple(REGISTRY[n].sym for n in names.split())
