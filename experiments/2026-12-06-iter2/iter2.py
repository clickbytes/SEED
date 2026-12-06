"""Iteration 2 experiments: 2A1 tie-aware recall, 2B1 atoms, 2B2 nuclei v2, 2E1 exponent vocabulary."""
from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction

import numpy as np

from seed import analogy, fit
from seed.atlas import shells
from seed.corpus import load
from seed.corpus.other_sciences import combined

RNG = np.random.default_rng(20261207)


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def a1():
    section("2A1 - tie-aware recall (hit if true error <= 1.5 x winner's)")
    sp = fit.build([1, 2, 3, 4, 5, 6], leaves=("n", 1, 2, 3, 4), max_leaves=5)
    cand = np.flatnonzero((sp.leaf_count >= 2) & (sp.leaf_count <= 4)
                          & (np.abs(sp.values) > 1e-3).all(axis=1) & (np.abs(sp.values) < 1e6).all(axis=1)
                          & (sp.values > 0).all(axis=1))
    truths = RNG.choice(cand, size=12, replace=False)
    noises = [1e-4, 1e-3, 1e-2, 5e-2]
    print(f"{'noise':>8}{'strict recall':>16}{'tie-aware recall':>20}{'median band size':>20}{'detect p<.01':>16}")
    res_by = {}
    for s in noises:
        strict = tie = det = 0
        band = []
        for r in truths:
            f = sp.values[int(r)]
            y = 3.7 * f * (1 + s * RNG.standard_normal(len(f)))
            res = fit.search(sp, y, "scale", n_null=100, null="matched")
            e = fit._errors(sp, y, "scale")
            best = float(e.min())
            strict += fit.same_shape(sp, res.row, f)
            tie += e[int(r)] <= 1.5 * best + 1e-15
            band.append(int((e <= 1.5 * best + 1e-15).sum()))
            det += res.p_chance < 0.01
        n = len(truths)
        res_by[s] = tie / n
        print(f"{s:>8.0e}{strict / n:>16.0%}{tie / n:>20.0%}{int(np.median(band)):>20}{det / n:>16.0%}")
    fa = 0
    for _ in range(40):
        y = np.sort(np.exp(RNG.uniform(0, 3, size=6)))
        fa += fit.search(sp, y, "scale", n_null=100, null="matched").p_chance < 0.01
    rec = min(res_by[s] for s in noises if s <= 1e-3)
    print(f"\nfalse alarms (monotone random, matched null): {fa}/40 = {fa / 40:.1%}")
    ok = rec >= 0.8 and fa / 40 <= 0.05
    print(f"tie-aware recall at noise <= 1e-3: {rec:.0%}   2A1 {'PASS' if ok else 'FAIL'}")


from seed.atlas.shells import GROUND_MULT, SYMS, madelung_fill, unpaired


def b1():
    section("2B1 - ground-state multiplicity Z=1..36 from Madelung order + Hund's rule")
    wrong = []
    for Z in range(1, 37):
        m = unpaired(madelung_fill(Z)) + 1
        if m != GROUND_MULT[Z - 1]:
            wrong.append((SYMS[Z - 1], m, GROUND_MULT[Z - 1]))
    ok = 36 - len(wrong)
    print(f"correct {ok}/36 = {ok / 36:.0%}")
    for s, m, t in wrong:
        print(f"  wrong: {s}  predicted multiplicity {m}, measured {t}")
    cu = unpaired(madelung_fill(29)) + 1
    print(f"note: Cu is predicted right (multiplicity {cu}) for the wrong reason: Madelung gives 3d9 4s2, "
          f"the real configuration is 3d10 4s1; both have one unpaired electron.")
    print(f"2B1 {'PASS' if ok / 36 >= 0.9 else 'FAIL'}")


def b2():
    section("2B2 - nuclear closures v2: the seven largest gaps, no threshold")
    target = set(shells.REAL_MAGIC)
    hits = total = 0
    best = (-1, None)
    for k in np.linspace(0, 0.15, 61):
        for m in np.linspace(0, 1, 51):
            ls = sorted(shells.levels(), key=lambda lv: lv.energy(float(k), float(m)))
            cum, gaps = 0, []
            for a, b in zip(ls, ls[1:]):
                cum += a.degeneracy
                if cum <= 140:
                    gaps.append((b.energy(float(k), float(m)) - a.energy(float(k), float(m)), cum))
            top = {c for g, c in sorted(gaps, reverse=True)[:7]}
            total += 1
            h = len(top & target)
            hits += top == target
            if h > best[0]:
                best = (h, (float(k), float(m)), sorted(top))
    print(f"grid points {total}; exactly the seven real closures: {hits} ({hits / total:.2%})")
    print(f"best overlap {best[0]}/7 at (kappa, mu) = {best[1]}: {best[2]}")
    print(f"2B2 {'PASS' if hits else 'FAIL'}")


def e1():
    section("2E1 - exponent vocabulary of power-law forms")
    def vocab(corpus, constants):
        c = Counter()
        for eq in corpus:
            f = analogy.power_form(eq, constants)
            if f:
                for e in f[1]:
                    c[e] += 1
        return c
    phys = vocab(load(), analogy.CONSTANTS)
    oth = vocab(combined(), frozenset({"R_gas", "F_far", "k_B", "h"}))
    for name, c in (("physics", phys), ("non-physics", oth)):
        tot = sum(c.values())
        print(f"\n{name}: {tot} exponents, {len(c)} distinct values")
        for e, k in c.most_common(12):
            print(f"  {str(e):>6}  {k:>4}  {k / tot:5.1%}")
        halfint = sum(k for e, k in c.items() if (2 * e).denominator == 1)
        print(f"  integer or half-integer share: {halfint / tot:.1%}")
    # null: exponents drawn uniformly from multiples of 1/6 in [-4, 4]
    pool = [Fraction(i, 6) for i in range(-24, 25) if i]
    draw = [RNG.choice(len(pool)) for _ in range(sum(phys.values()))]
    nh = sum(1 for d in draw if (2 * pool[d]).denominator == 1) / len(draw)
    print(f"\nnull (uniform over multiples of 1/6, |e| <= 4): integer or half-integer share {nh:.1%}")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("a1", a1), ("b1", b1), ("b2", b2), ("e1", e1)):
        if which in (name, "all"):
            fn()
