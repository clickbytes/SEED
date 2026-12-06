"""Analogy: laws that share a functional form in different symbols.

``seed.mining`` needs identical symbols, so it cannot see that Newton's and
Coulomb's laws are one form. Here symbols are abstracted:

* power laws are grouped by the exponent vector of their non-constant
  quantities (explicit ``y = C * prod x^a`` or implicit ``prod x^a = C``);
* other laws are grouped by a tree *skeleton* in which every maximal monomial
  becomes ``P`` (dimensionless) or ``X`` (dimensional).

A class that spans several domains is a lead, not a result: most such classes
trace to a known principle (Gauss's law, Poisson's equation, geometry).
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction

import sympy as sp

from .dimcheck import dimension_of
from .determinacy import is_monomial
from .equations import Corpus, Equation
from .symbols import REGISTRY

#: quantities that are the same in every problem; a law's form is its
#: dependence on everything else
CONSTANTS = frozenset({
    "c", "G", "hbar", "h", "k_B", "e", "epsilon_0", "mu_0", "sigma_SB",
    "m_e", "m_p", "alpha", "Lambda",
})


def _exponents(expr: sp.Expr, constants=CONSTANTS) -> dict[str, Fraction]:
    out: dict[str, Fraction] = {}
    for factor in sp.Mul.make_args(sp.sympify(expr)):
        base, exponent = factor.as_base_exp()
        if base.is_Symbol and base.name not in constants:
            out[base.name] = Fraction(int(exponent.p), int(exponent.q))
    return out


def power_form(eq: Equation, constants=CONSTANTS) -> tuple[str, tuple[Fraction, ...]] | None:
    left, right = _exponents(eq.lhs, constants), _exponents(eq.rhs, constants)
    if len(left) == 1 and right:
        ((_, head),) = left.items()
        return "y =", tuple(sorted(a / head for a in right.values()))
    merged = dict(left)
    for name, a in right.items():
        merged[name] = merged.get(name, Fraction(0)) - a
    exps = [a for a in merged.values() if a != 0]
    if len(exps) < 2:
        return None
    scale = max(abs(x) for x in exps)
    a = tuple(sorted(x / scale for x in exps))
    b = tuple(sorted(-x / scale for x in exps))
    return "implicit", max(a, b)


def skeleton(expr: sp.Expr, registry=REGISTRY) -> str:
    expr = sp.sympify(expr)
    if expr.is_number:
        return sp.sstr(expr)
    if is_monomial(expr):
        numeric, _ = expr.as_independent(*expr.free_symbols, as_Add=False)
        sign = "-" if numeric.is_negative else ""
        return sign + ("P" if dimension_of(expr, registry).is_dimensionless else "X")
    if isinstance(expr, sp.Add):
        return "(" + " + ".join(sorted(skeleton(a, registry) for a in expr.args)) + ")"
    if isinstance(expr, sp.Mul):
        mono = sp.Mul(*[a for a in expr.args if is_monomial(a)])
        rest = sorted(skeleton(a, registry) for a in expr.args if not is_monomial(a))
        return "*".join(([] if mono == 1 else [skeleton(mono, registry)]) + rest)
    if isinstance(expr, sp.Pow):
        return f"{skeleton(expr.base, registry)}^({sp.sstr(expr.exp)})"
    return f"{type(expr).__name__}({', '.join(skeleton(a, registry) for a in expr.args)})"


def _strip_power(expr: sp.Expr) -> sp.Expr:
    expr = sp.sympify(expr)
    while isinstance(expr, sp.Pow) and expr.exp.is_Rational:
        expr = expr.base
    return expr


@dataclass(frozen=True)
class FormClass:
    label: str
    equation_ids: tuple[str, ...]
    domains: tuple[str, ...]

    @property
    def cross_domain(self) -> bool:
        return len(self.domains) > 1


@dataclass
class AnalogyReport:
    power: list[FormClass]
    skeleton_classes: list[FormClass]
    inner_sums: list[FormClass]

    def cross_domain(self) -> list[FormClass]:
        return [c for c in self.power + self.skeleton_classes + self.inner_sums if c.cross_domain]

    def non_trivial_power(self) -> list[FormClass]:
        """Cross-domain power-law classes beyond plain proportionality / product."""
        out = []
        for c in self.power:
            if not c.cross_domain:
                continue
            exps = c.label.split("(", 1)[1].rstrip(")").split(", ")
            if len(exps) >= 2 and set(exps) != {"1"}:
                out.append(c)
        return out


def analyse(corpus: Corpus, min_size: int = 2, constants=CONSTANTS) -> AnalogyReport:
    power: dict[tuple, list[Equation]] = defaultdict(list)
    skel: dict[str, list[Equation]] = defaultdict(list)
    inner: dict[str, list[Equation]] = defaultdict(list)

    for eq in corpus:
        if is_monomial(sp.sympify(eq.lhs) / sp.sympify(eq.rhs)):
            form = power_form(eq, constants)
            if form is not None:
                power[form].append(eq)
            continue
        skel[skeleton(_strip_power(eq.rhs), corpus.registry)].append(eq)
        seen = set()
        for node in sp.preorder_traversal(sp.sympify(eq.rhs)):
            if isinstance(node, sp.Add):
                key = skeleton(node, corpus.registry)
                if key not in seen:
                    seen.add(key)
                    inner[key].append(eq)

    def classes(groups, labeller) -> list[FormClass]:
        out = [
            FormClass(labeller(k), tuple(e.eid for e in v), tuple(sorted({e.domain for e in v})))
            for k, v in groups.items() if len(v) >= min_size
        ]
        out.sort(key=lambda c: (-len(c.domains), -len(c.equation_ids), c.label))
        return out

    def power_label(k):
        style, exps = k
        text = ", ".join(str(x) for x in exps)
        return f"y = C * x^({text})" if style == "y =" else f"prod x^({text}) = C"

    return AnalogyReport(
        power=classes(power, power_label),
        skeleton_classes=classes(skel, lambda k: k),
        inner_sums=classes(inner, lambda k: k),
    )


def shuffled_cross_domain_counts(corpus: Corpus, n: int = 200, seed: int = 20261224) -> list[int]:
    """Number of cross-domain classes when domain labels are permuted over the equations.

    The first pass counted cross-domain classes without this control; iteration 24
    showed the count is the same under shuffled labels (25.0 +- 0.9 against 25).
    """
    import dataclasses
    import random

    rng = random.Random(seed)
    eqs = list(corpus)
    labels = [e.domain for e in eqs]
    out = []
    for _ in range(n):
        perm = labels[:]
        rng.shuffle(perm)
        shuffled = [dataclasses.replace(e, domain=d) for e, d in zip(eqs, perm)]
        out.append(len(analyse(Corpus(shuffled, corpus.registry)).cross_domain()))
    return out

