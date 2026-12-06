"""Command line entry point: ``seed <command>``."""

from __future__ import annotations

import argparse
import sys

import sympy as sp

from . import __version__
from . import analogy as analogy_mod
from . import codata as codata_mod
from . import determinacy as determinacy_mod
from . import ledger as ledger_mod
from . import meter as meter_mod
from .atlas import AdditiveComposition
from .atlas.composition import evaluate
from .buckingham import expected_group_count, pi_groups
from .corpus import load
from .equations import Kind
from .metrics import corpus_cost, rewrite
from .mining import group_by_shape, mine
from .symbols import REGISTRY


def _print(*args) -> None:
    print(*args, flush=True)


# -- commands --------------------------------------------------------------

def cmd_validate(args) -> int:
    corpus = load(strict=False)
    problems = corpus.validate()
    _print(f"symbols   {len(REGISTRY)} registered, {len(REGISTRY.dimensionless())} dimensionless")
    _print(f"equations {len(corpus)} loaded")
    for domain, count in corpus.domains().items():
        _print(f"  {domain:<18} {count}")
    kinds = {k.value: len(corpus.of_kind(k)) for k in Kind}
    _print("kinds     " + ", ".join(f"{k}={v}" for k, v in kinds.items() if v))
    duplicates = group_by_shape(corpus)
    if duplicates:
        _print("\nalgebraic duplicates (same statement, different form):")
        for key, ids in duplicates.items():
            _print(f"  {', '.join(ids)}")
    if problems:
        _print(f"\n{len(problems)} problem(s):")
        for eid, why in problems:
            _print(f"  {eid}: {why}")
        return 1
    _print("\nall entries dimensionally consistent, scoped and sourced")
    return 0


def cmd_pi(args) -> int:
    names = args.quantities
    unknown = [n for n in names if n not in REGISTRY]
    if unknown:
        _print(f"unknown symbol(s): {unknown}")
        return 2
    _print(f"quantities: {' '.join(names)}")
    _print(f"independent dimensionless groups expected: {expected_group_count(names)}")
    for group in pi_groups(names):
        _print(f"  {group}")
    return 0


def cmd_mine(args) -> int:
    corpus = load()
    candidates = mine(corpus, min_spread=args.min_spread)
    _print(f"{len(candidates)} recurring shapes in {len(corpus)} equations "
           f"(spread >= {args.min_spread})\n")
    _print(f"{'score':>7}  {'eqs':>4}  {'dom':>3}  shape")
    for cand in candidates[: args.top]:
        _print(f"{cand.score:7.2f}  {cand.spread:4d}  {len(cand.domains):3d}  "
               f"{sp.sstr(cand.expr)}")
    _print("\nA recurring shape is a lead, not a result: run `seed rewrite` to see "
           "whether naming it pays for itself.")
    return 0


def cmd_rewrite(args) -> int:
    corpus = load()
    try:
        definition = sp.sympify(args.definition, locals={s.name: s.sym for s in REGISTRY})
    except (sp.SympifyError, SyntaxError) as exc:
        _print(f"cannot parse definition: {exc}")
        return 2
    result = rewrite(corpus, definition, name=args.name)
    _print(f"corpus cost {corpus_cost(corpus)} nodes over {len(corpus)} equations\n")
    _print(result.summary())
    if result.shortened:
        _print("\nshortened: " + ", ".join(result.shortened))
    return 0


def cmd_atlas(args) -> int:
    report = evaluate(AdditiveComposition())
    _print(report.summary())
    _print("\nThe additive baseline is expected to fail here. Its failures are the "
           "bar any proposed signature has to clear.")
    return 0


def cmd_determinacy(args) -> int:
    corpus = load()
    rep = determinacy_mod.report(corpus)
    D = determinacy_mod.DeterminacyClass
    total = len(rep.entries)
    _print(f"{total} equations")
    _print(f"  fixed by units up to one pure number  {len(rep.of(D.FIXED)):>4}  ({rep.share(D.FIXED):.0f}%)"
           f"   of which definitions/identities: {rep.soft_fixed()}")
    _print(f"  power law, one number + exponents     {len(rep.of(D.POWER)):>4}  ({rep.share(D.POWER):.0f}%)")
    _print(f"  genuine function of groups            {len(rep.of(D.FUNCTION)):>4}  ({rep.share(D.FUNCTION):.0f}%)")
    _print(f"  trivial (no relation among units)     {len(rep.of(D.TRIVIAL)):>4}")
    _print(f"distinct pure numbers: {len(rep.distinct_numbers())}")
    _print("  " + ", ".join(rep.distinct_numbers()))
    if args.list:
        for d in rep.entries:
            num = "" if d.number is None else sp.sstr(d.number)
            _print(f"  {d.eid:<36}{d.cls.value:<9} k={d.groups}  {num}")
    return 0


def cmd_analogy(args) -> int:
    corpus = load()
    rep = analogy_mod.analyse(corpus)
    for title, classes in (("power-law forms", rep.power), ("skeleton forms", rep.skeleton_classes),
                           ("recurring inner sums", rep.inner_sums)):
        _print(f"\n{title}")
        for cls in classes:
            flag = "CROSS-DOMAIN" if cls.cross_domain else "one domain"
            _print(f"  {cls.label}   {len(cls.equation_ids)} laws, {len(cls.domains)} domain(s)  {flag}")
            if args.members:
                for eid in cls.equation_ids:
                    _print(f"      {eid}")
    _print(f"\ncross-domain classes: {len(rep.cross_domain())} "
           f"({len(rep.non_trivial_power())} power-law beyond plain proportionality/product)")
    if args.shuffle:
        counts = analogy_mod.shuffled_cross_domain_counts(corpus, args.shuffle)
        mean = sum(counts) / len(counts)
        share = sum(c >= len(rep.cross_domain()) for c in counts) / len(counts)
        _print(f"with domain labels shuffled ({args.shuffle} times): mean {mean:.1f} cross-domain classes; "
               f"{share:.0%} of shuffles reach the real count -- if that share is large the count says nothing about domains")
    _print("A class is a lead: check whether a known principle (Gauss, Poisson, geometry) explains it.")
    return 0


def cmd_meter(args) -> int:
    rows = codata_mod.parse(args.codata)
    targets = {name: rows[name] for name in args.rows}
    levels = meter_mod.enumerate_levels([r.value for r in targets.values()], max_leaves=args.leaves)
    for name, row in targets.items():
        cal = meter_mod.calibrate(row.value, row.relative_uncertainty, levels, n_null=args.nulls)
        _print(f"\n{name} = {row.value!r}   evidence budget {cal.budget_bits:.1f} bits")
        _print(f"  {'leaves':>6} {'candidates':>11}  {'best formula':<26}{'rel.err':>9}{'net bits':>9}{'p(chance)':>11}")
        for r in cal.sizes:
            _print(f"  {r.leaves:>6} {r.candidates:>11,}  {r.formula:<26}{r.rel_error:>9.1e}{r.net_bits:>+9.1f}{r.p_chance:>11.3f}")
        _print(f"  corrected for choosing the size afterwards: p = {cal.corrected_p:.3f}")
        _print(f"  random numbers here are matched to {cal.median_null_error:.1e} (median); "
               f"a 1-in-1000 match needs < {cal.error_for_1_in_1000:.1e}")
    return 0


def cmd_ledger(args) -> int:
    ledger = ledger_mod.build().fill_from_codata(codata_mod.parse(args.codata))
    problems = ledger.check()
    sm = ledger.roots(tag="sm")
    _print(f"{len(ledger)} nodes   independent Standard Model inputs: {len(sm)}")
    _print(f"roots outside the Standard Model: {[n.name for n in ledger.roots() if 'sm' not in n.tags]}")
    _print(f"conventional (unit system): {[n.name for n in ledger.with_status(ledger_mod.Status.CONVENTIONAL)]}")
    L = ledger_mod.Link
    derived = ledger.with_status(ledger_mod.Status.DERIVED)
    _print(f"derived: {len(derived)}   relations: {sum(n.link is L.RELATION for n in derived)}   "
           f"definitions: {sum(n.link is L.DEFINITION for n in derived)}   "
           f"relabellings: {sum(n.link is L.RELABELLING for n in derived)}")
    _print(f"explained (checkable relations) per input: "
           f"{len(ledger.explained())} / {len(sm)}")
    inc = ledger.roots(include_proposed=True, tag="sm")
    _print(f"\nif the three hypotheses held, inputs would drop {len(sm)} -> {len(inc)}:")
    for n in ledger:
        if n.proposed_parents:
            _print(f"  {n.name:<12} from {', '.join(n.proposed_parents)}: {n.proposed_note}")
    if args.nodes:
        _print("")
        for n in ledger:
            parents = ",".join(n.parents) or "-"
            val = "" if n.value is None else f"{n.value:.6g} {n.unit}"
            _print(f"  {n.name:<14}{n.status.value:<13}{(n.link.value if n.link else ''):<12}{val:<24}<- {parents}")
    if problems:
        _print("\nproblems:")
        for pr in problems:
            _print("  " + pr)
        return 1
    return 0


def _experiments_root():
    from pathlib import Path
    return Path(__file__).resolve().parents[2] / "experiments"


def _experiment_scripts():
    """{name: path}: every ``*.py`` under a dated experiment folder, named ``folder/file``."""
    root = _experiments_root()
    out = {}
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        for script in sorted(folder.glob("*.py")):
            out[f"{folder.name}/{script.stem}"] = script
    return out


def cmd_experiments(args) -> int:
    import subprocess
    import sys

    scripts = _experiment_scripts()
    if args.action == "list" or not args.name:
        for name in scripts:
            print(name)
        return 0
    matches = [n for n in scripts if n == args.name or n.endswith("/" + args.name)]
    if len(matches) != 1:
        print(f"no unique experiment {args.name!r}; try `seed experiments list`", file=sys.stderr)
        return 2
    path = scripts[matches[0]]
    extra = list(args.extra)
    if not extra and "allascii.txt" in path.read_text(encoding="utf-8")[:3000]:
        extra = [str(codata_mod.DEFAULT_PATH)]          # scripts that document a CODATA path argument
    return subprocess.call([sys.executable, str(path), *extra], cwd=path.parent)


def cmd_report(args) -> int:
    rc = cmd_validate(args)
    _print("\n" + "=" * 72 + "\nrecurring shapes\n" + "=" * 72)
    args.min_spread, args.top = 2, 15
    cmd_mine(args)
    _print("\n" + "=" * 72 + "\nbaseline: known composite parameters\n" + "=" * 72)
    corpus = load()
    for name, text in (("Xi_g", "G*M/(r*c**2)"), ("beta", "v/c")):
        definition = sp.sympify(text, locals={s.name: s.sym for s in REGISTRY})
        _print("")
        _print(rewrite(corpus, definition, name=name).summary())
    _print("\n" + "=" * 72 + "\nATLAS composition baseline\n" + "=" * 72)
    cmd_atlas(args)
    return rc


# -- parser ----------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="seed",
        description="Search for shared mathematical structure across physical laws.",
    )
    parser.add_argument("--version", action="version", version=f"seed {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("validate", help="load the corpus and check every entry")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("pi", help="dimensionless groups of a set of quantities")
    p.add_argument("quantities", nargs="+", help="registered symbol names, e.g. G M r c")
    p.set_defaults(func=cmd_pi)

    p = sub.add_parser("mine", help="rank recurring expression shapes")
    p.add_argument("--top", type=int, default=20)
    p.add_argument("--min-spread", dest="min_spread", type=int, default=2)
    p.set_defaults(func=cmd_mine)

    p = sub.add_parser("rewrite", help="measure what naming one structure actually saves")
    p.add_argument("definition", help='expression, e.g. "G*M/(r*c**2)"')
    p.add_argument("--name", default="Xi")
    p.set_defaults(func=cmd_rewrite)

    p = sub.add_parser("atlas", help="run the composition baseline over the control set")
    p.set_defaults(func=cmd_atlas)

    p = sub.add_parser("determinacy", help="how much of each law is fixed by its units")
    p.add_argument("--list", action="store_true", help="list every equation")
    p.set_defaults(func=cmd_determinacy)

    p = sub.add_parser("analogy", help="laws sharing a functional form across domains")
    p.add_argument("--members", action="store_true")
    p.add_argument("--shuffle", type=int, default=0, help="also run the shuffled-domain null this many times")
    p.set_defaults(func=cmd_analogy)

    p = sub.add_parser("meter", help="chance-calibrated formula search for CODATA rows")
    p.add_argument("rows", nargs="*", default=["inverse fine-structure constant", "proton-electron mass ratio"])
    p.add_argument("--leaves", type=int, default=4)
    p.add_argument("--nulls", type=int, default=4000)
    p.add_argument("--codata", default=str(codata_mod.DEFAULT_PATH))
    p.set_defaults(func=cmd_meter)

    p = sub.add_parser("ledger", help="independent parameters and the dependency graph")
    p.add_argument("--nodes", action="store_true")
    p.add_argument("--codata", default=str(codata_mod.DEFAULT_PATH))
    p.set_defaults(func=cmd_ledger)

    p = sub.add_parser("experiments", help="list or run the dated experiment scripts")
    p.add_argument("action", choices=["list", "run"])
    p.add_argument("name", nargs="?", help="folder/script or a unique script name, e.g. iter14")
    p.add_argument("extra", nargs="*", help="arguments passed to the script")
    p.set_defaults(func=cmd_experiments)

    p = sub.add_parser("report", help="everything above, in one pass")
    p.set_defaults(func=cmd_report)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
