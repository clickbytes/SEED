"""How much does each law say beyond its units? Which laws share a form?

Two analyses over the corpus, neither of which the existing miner can do.

1. DETERMINACY. Buckingham's theorem: an equation among n quantities whose
   dimensions span rank r is a relation among k = n - r pure numbers. If
   k = 1 the entire law is "one dimensionless group equals a constant": once
   you know WHICH quantities matter, dimensional analysis writes the formula
   and physics supplies a single number. That number is the law's information
   content beyond its units, and it is the baseline methodology rule 10 asks
   for.

2. ANALOGY. `seed.mining` finds shared sub-expressions only when the SYMBOLS
   are the same, so it cannot see that Newton's and Coulomb's force laws are
   one form. Here every law is reduced to its functional form with symbols
   abstracted away, and laws from different domains are grouped by form.

usage:  python determinacy.py
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

import sympy as sp

from seed.buckingham import dimension_matrix
from seed.corpus import load
from seed.dimcheck import dimension_of
from seed.equations import Equation, Kind
from seed.symbols import REGISTRY

#: quantities that are the same in every problem; a law's FORM is its
#: dependence on everything else
CONSTANTS = {"c", "G", "hbar", "h", "k_B", "e", "epsilon_0", "mu_0", "sigma_SB",
             "m_e", "m_p", "alpha"}


def is_monomial(expr: sp.Expr) -> bool:
    """Number times a product of rational powers of symbols."""
    expr = sp.sympify(expr)
    for factor in sp.Mul.make_args(expr):
        base, exponent = factor.as_base_exp()
        if not exponent.is_Rational:
            return False
        if not (base.is_Symbol or base.is_number):
            return False
    return True


def groups_count(eq: Equation) -> tuple[int, int, int]:
    names = sorted(eq.free_names)
    rank = dimension_matrix(names).rank()
    return len(names), rank, len(names) - rank


def pure_number(eq: Equation) -> sp.Expr:
    """The numeric coefficient of a monomial law, rhs / lhs."""
    ratio = sp.sympify(eq.rhs) / sp.sympify(eq.lhs)
    numeric, _ = ratio.as_independent(*ratio.free_symbols, as_Add=False)
    return sp.nsimplify(numeric)


# --------------------------------------------------------------------------
# functional form
# --------------------------------------------------------------------------

def _exponents(expr: sp.Expr) -> dict[str, Fraction]:
    out: dict[str, Fraction] = {}
    for factor in sp.Mul.make_args(sp.sympify(expr)):
        base, exponent = factor.as_base_exp()
        if base.is_Symbol and base.name not in CONSTANTS:
            out[base.name] = Fraction(int(exponent.p), int(exponent.q))
    return out


def power_law_form(eq: Equation) -> tuple[str, tuple[Fraction, ...]] | None:
    """The law's dependence on its non-constant quantities.

    ``("y =", exps)``  when the left side is one variable: y = C * prod x_i^a_i,
                       reported as the sorted a_i.
    ``("implicit", exps)``  otherwise (a product, or a constant, on the left):
                       prod x_i^a_i = C, exponents up to overall scale and sign.
    """
    left, right = _exponents(eq.lhs), _exponents(eq.rhs)
    if len(left) == 1 and right:
        (_, head), = left.items()
        return "y =", tuple(sorted(a / head for a in right.values()))
    merged = dict(left)
    for name, a in right.items():
        merged[name] = merged.get(name, Fraction(0)) - a
    exponents = [a for a in merged.values() if a != 0]
    if len(exponents) < 2:
        return None
    scale = max(abs(x) for x in exponents)
    a = tuple(sorted(x / scale for x in exponents))
    b = tuple(sorted(-x / scale for x in exponents))
    return "implicit", max(a, b)


def skeleton(expr: sp.Expr) -> str:
    """Tree shape with every maximal monomial replaced by a placeholder.

    ``P`` is a dimensionless monomial, ``X`` a dimensional one, a leading
    ``-`` keeps the sign. Which symbols are inside is deliberately forgotten.
    """
    expr = sp.sympify(expr)
    if expr.is_number:
        return sp.sstr(expr)
    if is_monomial(expr):
        numeric, _ = expr.as_independent(*expr.free_symbols, as_Add=False)
        sign = "-" if numeric.is_negative else ""
        return sign + ("P" if dimension_of(expr, REGISTRY).is_dimensionless else "X")
    if isinstance(expr, sp.Add):
        return "(" + " + ".join(sorted(skeleton(a) for a in expr.args)) + ")"
    if isinstance(expr, sp.Mul):
        mono = sp.Mul(*[a for a in expr.args if is_monomial(a)])
        rest = sorted(skeleton(a) for a in expr.args if not is_monomial(a))
        head = [] if mono == 1 else [skeleton(mono)]
        return "*".join(head + rest)
    if isinstance(expr, sp.Pow):
        return f"{skeleton(expr.base)}^({sp.sstr(expr.exp)})"
    return f"{type(expr).__name__}({', '.join(skeleton(a) for a in expr.args)})"


def strip_power(text_expr: sp.Expr) -> sp.Expr:
    expr = sp.sympify(text_expr)
    while isinstance(expr, sp.Pow) and expr.exp.is_Rational:
        expr = expr.base
    return expr


def section(title: str) -> None:
    print("\n" + "=" * 78 + f"\n{title}\n" + "=" * 78)


def main() -> None:
    corpus = load()

    # ---- 1. determinacy -------------------------------------------------
    section("1. DETERMINACY - what is left of each law once the units are accounted for")
    rows = []
    for eq in corpus:
        n, rank, k = groups_count(eq)
        mono = is_monomial(sp.sympify(eq.lhs) / sp.sympify(eq.rhs))
        rows.append((eq, n, rank, k, mono))

    fixed = [r for r in rows if r[3] == 1]
    power = [r for r in rows if r[3] >= 2 and r[4]]
    function = [r for r in rows if r[3] >= 2 and not r[4]]

    print(f"\nA. fixed by units up to ONE pure number (k = 1): {len(fixed)} of {len(corpus)}")
    print(f"   {'equation':<34}{'kind':<12}{'quantities':>10}  the number")
    for eq, n, rank, k, mono in fixed:
        print(f"   {eq.eid:<34}{eq.kind.value:<12}{n:>10}  {sp.sstr(pure_number(eq))}")

    print(f"\nB. power laws with k >= 2: units leave k - 1 exponent(s) free, plus one number: {len(power)}")
    print(f"   {'equation':<34}{'kind':<12}{'k':>3}  the number")
    for eq, n, rank, k, mono in power:
        print(f"   {eq.eid:<34}{eq.kind.value:<12}{k:>3}  {sp.sstr(pure_number(eq))}")

    print(f"\nC. genuine functions of dimensionless groups (not a power law): {len(function)}")
    print(f"   {'equation':<34}{'kind':<12}{'k':>3}  form of the right-hand side")
    for eq, n, rank, k, mono in function:
        print(f"   {eq.eid:<34}{eq.kind.value:<12}{k:>3}  {skeleton(eq.rhs)}")

    numbers = sorted({sp.sstr(pure_number(eq)) for eq, *_ in fixed + power})
    total = len(corpus)
    print(f"\nsummary over {total} equations")
    soft = sum(1 for eq, *_ in fixed if eq.kind in (Kind.DEFINITION, Kind.IDENTITY))
    print(f"   {len(fixed):>3} ({100 * len(fixed) / total:.0f}%)  one pure number each; the rest is dimensional analysis")
    print(f"        ({soft} of them are definitions or identities, {len(fixed) - soft} are laws, solutions or approximations)")
    print(f"   {len(power):>3} ({100 * len(power) / total:.0f}%)  one pure number plus small rational exponents")
    print(f"   {len(function):>3} ({100 * len(function) / total:.0f}%)  a function, i.e. more than a finite list of numbers")
    print(f"   distinct pure numbers in A and B: {len(numbers)}")
    print("   " + ", ".join(numbers))
    print("\n   None of those numbers is measured. They are geometry (4*pi, 3/5), counting (1/2)")
    print("   or convention (1). The measured content of the corpus sits entirely in the")
    print("   constants; the equations themselves add rational exponents and a few functions.")

    # ---- 2. analogy -----------------------------------------------------
    section("2. ANALOGY - laws that are the same form in different symbols")

    by_power: dict[tuple, list[Equation]] = defaultdict(list)
    for eq, n, rank, k, mono in rows:
        if mono:
            form = power_law_form(eq)
            if form is not None:
                by_power[form].append(eq)

    def describe(form: tuple) -> str:
        style, exps = form
        text = ", ".join(str(x) for x in exps)
        return f"y = C * x^({text})" if style == "y =" else f"prod x^({text}) = C"

    print("\npower laws, grouped by the exponents of their non-constant quantities")
    ordered = sorted(by_power.items(),
                     key=lambda kv: (-len({e.domain for e in kv[1]}), -len(kv[1]), str(kv[0])))
    for form, eqs in ordered:
        domains = sorted({e.domain for e in eqs})
        if len(eqs) < 2:
            continue
        flag = "CROSS-DOMAIN" if len(domains) > 1 else "one domain"
        print(f"\n  {describe(form)}   {len(eqs)} laws, {len(domains)} domain(s)   {flag}")
        for eq in eqs:
            print(f"      {eq.eid:<34} {sp.sstr(eq.lhs)} = {sp.sstr(eq.rhs)}")

    by_skeleton: dict[str, list[Equation]] = defaultdict(list)
    cores: dict[str, set[str]] = defaultdict(set)
    core_domains: dict[str, set[str]] = defaultdict(set)
    for eq, n, rank, k, mono in rows:
        if mono:
            continue
        by_skeleton[skeleton(strip_power(eq.rhs))].append(eq)
        for node in sp.preorder_traversal(sp.sympify(eq.rhs)):
            if isinstance(node, sp.Add):
                cores[skeleton(node)].add(eq.eid)
                core_domains[skeleton(node)].add(eq.domain)

    print("\nnon-power-law forms (monomials abstracted: P dimensionless, X dimensional; outer power removed)")
    for form, eqs in sorted(by_skeleton.items(), key=lambda kv: -len(kv[1])):
        domains = sorted({e.domain for e in eqs})
        flag = "CROSS-DOMAIN" if len(domains) > 1 else ""
        print(f"\n  {form}   {len(eqs)} law(s)   {flag}")
        for eq in eqs:
            print(f"      {eq.eid:<34} {sp.sstr(eq.rhs)}")

    print("\nshared inner structure (a sum that recurs inside several laws)")
    for core, eids in sorted(cores.items(), key=lambda kv: -len(kv[1])):
        if len(eids) >= 2:
            print(f"  {core}   inside {len(eids)} laws, {len(core_domains[core])} domain(s): "
                  + ", ".join(sorted(eids)))

    multi = {f: e for f, e in by_power.items() if len(e) >= 2}
    cross_power = sum(1 for eqs in multi.values() if len({e.domain for e in eqs}) > 1)
    nontrivial = sum(1 for (style, exps), eqs in multi.items()
                     if len({e.domain for e in eqs}) > 1 and len(exps) >= 2 and set(exps) != {1})
    cross_skel = sum(1 for eqs in by_skeleton.values() if len({e.domain for e in eqs}) > 1)
    print(f"\nforms shared across domains: {cross_power} power-law "
          f"({nontrivial} of them more than plain proportionality or a plain product), "
          f"{cross_skel} non-power-law")
    print("For comparison, `seed mine` (same symbols required) found 0 cross-domain shapes.")


if __name__ == "__main__":
    main()
