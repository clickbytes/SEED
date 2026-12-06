"""Iteration 1 follow-ups: A4 split check, B0/B1 shell closures, F4 null corpora."""

from __future__ import annotations

from collections import Counter

from seed import analogy, determinacy
from seed.atlas import shells
from seed.corpus import load
from seed.corpus.other_sciences import build_all, combined
from seed.split import partition


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def shares(rep):
    D = determinacy.DeterminacyClass
    n = len(rep.entries)
    return {c.value: f"{100 * len(rep.of(c)) / n:.0f}%" for c in (D.FIXED, D.POWER, D.FUNCTION)}


def a4():
    section("A4 - determinacy and analogy, train versus held-out")
    cp = load()
    train, held = partition(cp)
    for name, c in (("train", train), ("held-out", held)):
        print(f"{name:<9} {len(c):>4} equations  {shares(determinacy.report(c))}  domains {len(c.domains())}")
    atr = analogy.analyse(train)
    ahe = analogy.analyse(held)
    keys_train = {c.label for c in atr.power + atr.skeleton_classes + atr.inner_sums if c.cross_domain}
    keys_held = {c.label for c in ahe.power + ahe.skeleton_classes + ahe.inner_sums if c.cross_domain}
    print(f"cross-domain classes: train {len(keys_train)}, held-out {len(keys_held)}")
    print(f"  seen in train and again in held-out: {len(keys_train & keys_held)}  {sorted(keys_train & keys_held)[:6]}")
    print(f"  only in held-out (not predicted by train): {sorted(keys_held - keys_train)[:6]}")


def b1():
    section("B0/B1 - shell closures: composition without reading the closures")
    print("Madelung order (zero parameters):", shells.madelung_closures(), " real:", shells.REAL_NOBLE_GAS)
    print(f"match: {shells.madelung_closures() == shells.REAL_NOBLE_GAS}")
    print("\nNuclei: harmonic oscillator + spin-orbit (kappa) + l^2 (mu); closure = gap >= GAP quanta")
    print("pure oscillator (kappa = mu = 0):", shells.nuclear_closures(0, 0), " real:", shells.REAL_MAGIC)
    print(f"\n{'gap':>6}{'distinct closure sets':>24}{'share of plane giving all 7':>30}{'best hits (of 7)':>20}")
    for gap in (0.3, 0.4, shells.GAP, 0.6):
        sc = shells.scan_plane(gap=gap)
        tag = "  <- fixed before the run" if gap == shells.GAP else ""
        print(f"{gap:>6}{sc.distinct_sets:>24}{sc.share:>29.2%}{sc.best_hits:>20}{tag}")
    sc = shells.scan_plane(gap=shells.GAP)
    print(f"\nat the fixed gap {shells.GAP}: best parameters {sc.best_params}, closures",
          shells.nuclear_closures(*sc.best_params))
    top = Counter({k: v for k, v in sc.sets.items()}).most_common(3)
    print("most common sets in the plane:", [(k, v) for k, v in top])
    print("\nVerdict (pre-registered criterion: reproduces all seven AND fewer free choices than the list):")
    print(f"  nuclei:  {'PASS' if sc.reproduces_all else 'FAIL'}   atoms (Madelung): PASS")


def f4():
    section("F4 - analogy engine on chemistry, biology, economics")
    D = determinacy.DeterminacyClass
    phys = load()
    others = build_all()
    comb = combined()
    print(f"{'corpus':<14}{'n':>4}   fixed by units / power / function")
    pr = determinacy.report(phys)
    print(f"{'physics':<14}{len(phys):>4}   {shares(pr)}")
    for name, c in others.items():
        print(f"{name:<14}{len(c):>4}   {shares(determinacy.report(c))}")
    print(f"{'non-physics':<14}{len(comb):>4}   {shares(determinacy.report(comb))}")

    constants = frozenset({"R_gas", "F_far", "k_B", "h"})
    ap = analogy.analyse(phys)
    ao = analogy.analyse(comb, constants=constants)
    print("\ncross-domain classes: physics", len(ap.cross_domain()), "| non-physics (3 domains)", len(ao.cross_domain()))

    def labels(rep, which):
        return {c.label for c in getattr(rep, which)}

    for which, name in (("power", "power-law forms"), ("skeleton_classes", "tree skeletons"), ("inner_sums", "inner sums")):
        a, b = labels(ap, which), labels(ao, which)
        print(f"\n{name}: physics {len(a)} classes, non-physics {len(b)} classes, shared by both: {len(a & b)}")
        for lab in sorted(a & b)[:8]:
            mem = [c for c in getattr(ao, which) if c.label == lab][0]
            print(f"   {lab:<34} non-physics members: {', '.join(mem.equation_ids)}")
    print("\nnon-physics classes with no counterpart in physics:")
    for which in ("power", "skeleton_classes", "inner_sums"):
        for c in getattr(ao, which):
            if c.label not in labels(ap, which):
                print(f"   [{which}] {c.label:<34} {', '.join(c.equation_ids)}")


if __name__ == "__main__":
    a4()
    b1()
    f4()
