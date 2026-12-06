"""Table-driven corpus entries.

A row is ``(eid, name, domain, lhs, rhs, kind, regime[, tags])`` with ``lhs``
and ``rhs`` written as strings over registered symbol names. Symbols resolve
through the registry, so an unregistered name fails loudly at load time, and
the usual dimension / regime / source checks run on the result.
"""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ..symbols import REGISTRY

SOURCE = "standard textbook result; no specific reference checked yet"

_K = {"law": Kind.LAW, "sol": Kind.SOLUTION, "def": Kind.DEFINITION,
      "approx": Kind.APPROXIMATION, "id": Kind.IDENTITY}


def _namespace(registry=REGISTRY) -> dict[str, sp.Symbol]:
    return {s.name: s.sym for s in registry}


def build(rows, registry=REGISTRY, source: str = SOURCE) -> list[Equation]:
    ns = _namespace(registry)
    out = []
    for row in rows:
        eid, name, domain, lhs, rhs, kind, regime, *rest = row
        tags = tuple(rest[0]) if rest else ()
        out.append(Equation(
            eid=eid, name=name, domain=domain,
            lhs=sp.sympify(lhs, locals=ns), rhs=sp.sympify(rhs, locals=ns),
            kind=_K[kind], regime=regime, source=source, tags=tags,
        ))
    return out
