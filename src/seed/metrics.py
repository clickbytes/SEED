"""Metrics: coverage, description length, and honest compression accounting.

Two numbers from the concept note are implemented here:

* coverage ``P`` -- share of corpus entries a candidate actually shortens;
* cost reduction ``K = 1 - L_after / L_before``.

``L_after`` includes the cost of *defining* every structure that was
introduced. Without that term the metric rewards renaming, which is why the
concept note calls this level-I (notation) compression. A positive ``K`` here
is evidence about notation, not about physics.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import sympy as sp

from .canonical import node_count
from .equations import Corpus, Equation


@dataclass(frozen=True, slots=True)
class CostModel:
    """What a description costs, in nodes.

    Spelled out so that both sides of a comparison are measured in the same
    language -- the requirement the concept note puts on ``L_before`` and
    ``L_after``.
    """

    #: cost of one expression-tree node (operator, symbol or number)
    node: int = 1
    #: fixed overhead for introducing a named definition
    definition_overhead: int = 2

    def equation_cost(self, eq: Equation) -> int:
        return self.node * (node_count(eq.lhs) + node_count(eq.rhs))

    def expression_cost(self, expr: sp.Expr) -> int:
        return self.node * node_count(expr)

    def definition_cost(self, expr: sp.Expr) -> int:
        return self.definition_overhead + self.expression_cost(expr)


DEFAULT_COST = CostModel()


@dataclass
class RewriteResult:
    """Outcome of substituting one candidate structure through a corpus."""

    name: str
    definition: sp.Expr
    cost_before: int
    cost_after_equations: int
    definition_cost: int
    shortened: list[str] = field(default_factory=list)
    lengthened: list[str] = field(default_factory=list)
    unchanged: list[str] = field(default_factory=list)
    total_equations: int = 0

    @property
    def cost_after(self) -> int:
        """Equations plus the definition that made them shorter."""
        return self.cost_after_equations + self.definition_cost

    @property
    def coverage(self) -> float:
        """``P``: share of entries whose written form got shorter."""
        if not self.total_equations:
            return 0.0
        return 100.0 * len(self.shortened) / self.total_equations

    @property
    def reduction(self) -> float:
        """``K``: cost reduction in percent, definition included."""
        if not self.cost_before:
            return 0.0
        return 100.0 * (1 - self.cost_after / self.cost_before)

    @property
    def naive_reduction(self) -> float:
        """``K`` with the definition left out -- the number not to report."""
        if not self.cost_before:
            return 0.0
        return 100.0 * (1 - self.cost_after_equations / self.cost_before)

    def summary(self) -> str:
        return (
            f"{self.name} := {sp.sstr(self.definition)}\n"
            f"  coverage P        {self.coverage:6.1f}%  "
            f"({len(self.shortened)}/{self.total_equations} entries shortened)\n"
            f"  cost before       {self.cost_before:6d} nodes\n"
            f"  cost after        {self.cost_after:6d} nodes "
            f"(equations {self.cost_after_equations} + definition {self.definition_cost})\n"
            f"  reduction K       {self.reduction:6.1f}%  "
            f"(without the definition: {self.naive_reduction:.1f}% -- do not report this)"
        )


def rewrite(
    corpus: Corpus,
    definition: sp.Expr,
    name: str = "Xi",
    cost: CostModel = DEFAULT_COST,
) -> RewriteResult:
    """Substitute ``definition`` by a single symbol throughout ``corpus``.

    Substitution is structural (sympy ``subs``), so ``2*G*M/(r*c**2)`` becomes
    ``2*Xi`` but a differently distributed form may not match. An unmatched
    equation counts as unchanged, never as an improvement.
    """
    placeholder = sp.Symbol(name, positive=True)
    result = RewriteResult(
        name=name,
        definition=definition,
        cost_before=0,
        cost_after_equations=0,
        definition_cost=cost.definition_cost(definition),
        total_equations=len(corpus),
    )

    for eq in corpus:
        before = cost.equation_cost(eq)
        new_lhs = sp.sympify(eq.lhs).subs(definition, placeholder)
        new_rhs = sp.sympify(eq.rhs).subs(definition, placeholder)
        after = cost.node * (node_count(new_lhs) + node_count(new_rhs))
        result.cost_before += before
        result.cost_after_equations += after
        if after < before:
            result.shortened.append(eq.eid)
        elif after > before:
            result.lengthened.append(eq.eid)
        else:
            result.unchanged.append(eq.eid)

    return result


def corpus_cost(corpus: Corpus, cost: CostModel = DEFAULT_COST) -> int:
    return sum(cost.equation_cost(eq) for eq in corpus)
