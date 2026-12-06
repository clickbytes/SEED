"""Iteration 3: 3N1 leak-free nuclei, 3N2 configurations, 3N3 exponent null, 3N4 diatomic molecules."""
from __future__ import annotations

import sys
from fractions import Fraction

import numpy as np
import sympy as sp

from seed import analogy
from seed.atlas import shells
from seed.corpus import load
from seed.symbols import REGISTRY

RNG = np.random.default_rng(20261208)


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def closures_rel(k, m, c):
    ls = sorted(shells.levels(), key=lambda lv: lv.energy(k, m))
    cum, gaps = 0, []
    for a, b in zip(ls, ls[1:]):
        cum += a.degeneracy
        if cum <= 140:
            gaps.append((b.energy(k, m) - a.energy(k, m), cum))
    med = float(np.median([g for g, _ in gaps]))
    return {n for g, n in gaps if g >= c * med and g > 1e-9}


def n1():
    section("3N1 - nuclear closures without k: gap >= c x median gap")
    target = set(shells.REAL_MAGIC)
    for c in (2, 3, 4):
        total = hit = 0
        best = (-1, None, None)
        for k in np.linspace(0, 0.15, 61):
            for m in np.linspace(0, 1, 51):
                cl = closures_rel(float(k), float(m), c)
                total += 1
                hit += cl == target
                score = len(cl & target) - 0.5 * len(cl - target)
                if score > best[0]:
                    best = (score, (float(k), float(m)), sorted(cl))
        tag = "  <- pre-registered" if c == 3 else ""
        print(f"c = {c}: exact in {hit}/{total} ({hit / total:.2%}); best {best[1]} -> {best[2]}{tag}")
    print("3N1 gate (c = 3 exact somewhere): see the line above")


# valence configurations by experiment (n, l, k) beyond the argon core, Z = 19..36 exceptions only matter
EXCEPT = {24: "3d5 4s1", 29: "3d10 4s1"}


def n2():
    section("3N2 - full configurations: Madelung vs experiment")
    wrong = []
    for Z in range(1, 37):
        occ = {(n, l): k for n, l, k in shells.madelung_fill(Z)}
        s = " ".join(f"{n}{'spdf'[l]}{k}" for (n, l), k in sorted(occ.items(), key=lambda t: (t[0][0] + t[0][1], t[0][0])))
        if Z in EXCEPT:
            wrong.append((shells.SYMS[Z - 1], s, EXCEPT[Z]))
    print(f"configurations correct: {36 - len(wrong)}/36 (the only known deviations in Z <= 36 are Cr and Cu)")
    for sym, pred, real in wrong:
        print(f"  {sym}: Madelung ends ...{pred.split()[-2:]}; real valence {real}")
    print("3N2 is bookkeeping: the exception list (Cr, Cu) is entered by hand from the literature, so 34/36 is a statement, not a test.")


def n3():
    section("3N3 - is the exponent vocabulary just dimensional structure?")
    names = [s.name for s in REGISTRY]
    from seed.dimensions import Dimension
    vec = {}
    for s in REGISTRY:
        vec[s.name] = [Fraction(x) for x in s.dimension.exponents]
    if any(v is None for v in vec.values()):
        print("dimension vectors unavailable"); return
    nonzero = [n for n in names if any(vec[n])]
    ints = ones = tot = 0
    got = 0
    for _ in range(20000):
        k = int(RNG.integers(3, 5))
        pick = list(RNG.choice(nonzero, size=k, replace=False))
        M = sp.Matrix([[vec[n][i] for n in pick] for i in range(len(vec[pick[0]]))])
        ns = M.nullspace()
        if len(ns) != 1 or ns[0][0] == 0:
            continue
        v = ns[0] / ns[0][0]
        got += 1
        for x in v[1:]:
            e = Fraction(int(x.p), int(x.q))
            tot += 1
            ints += (2 * e).denominator == 1
            ones += abs(e) == 1
    print(f"null: {got} random monomials from the registry; {tot} exponents")
    print(f"  integer or half-integer share: {ints / tot:.1%};  exactly +-1: {ones / tot:.1%}")
    c = 0; ci = 0; c1 = 0
    for eq in load():
        f = analogy.power_form(eq)
        if f:
            for e in f[1]:
                c += 1; ci += (2 * e).denominator == 1; c1 += abs(e) == 1
    print(f"corpus: {c} exponents; integer or half-integer {ci / c:.1%}; exactly +-1 {c1 / c:.1%}")


# molecular orbitals, valence, order of filling; (name, degeneracy, bonding sign)
def mo_order(pi_first):
    sig_s, sig_s_a = ("s2s", 1, +1), ("s2s*", 1, -1)
    pi = ("p2p", 2, +1)
    pi_a = ("p2p*", 2, -1)
    sg = ("s2p", 1, +1)
    sg_a = ("s2p*", 1, -1)
    return [sig_s, sig_s_a, pi, sg, pi_a, sg_a] if pi_first else [sig_s, sig_s_a, sg, pi, pi_a, sg_a]


KNOWN = {"Li2": (1, False), "Be2": (0, False), "B2": (1, True), "C2": (2, False), "N2": (3, False),
         "O2": (2, True), "F2": (1, False), "Ne2": (0, False)}


def n4():
    section("3N4 - homonuclear diatomics from valence MO filling")
    ok = 0
    for i, name in enumerate(KNOWN):
        Z = 3 + i
        ve = 2 * (Z - 2)                           # valence electrons for both atoms
        order = mo_order(pi_first=Z <= 7)
        left, bond, anti, unp = ve, 0, 0, 0
        for _, g, sign in order:
            k = min(left, 2 * g)
            left -= k
            unp += k if k <= g else 2 * g - k
            if sign > 0:
                bond += k
            else:
                anti += k
        bo = (bond - anti) / 2
        mag = unp > 0
        eb, em = KNOWN[name]
        good = bo == eb and mag == em
        ok += good
        print(f"  {name:<4} valence e {ve:>2}: bond order {bo:g} (real {eb}), paramagnetic {mag} (real {em})  {'ok' if good else 'WRONG'}")
    print(f"3N4 {ok}/8  {'PASS' if ok == 8 else 'FAIL'}")
    print("note: the pi-before-sigma ordering for B2, C2, N2 is an input taken from spectroscopy, not derived.")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("n1", n1), ("n2", n2), ("n3", n3), ("n4", n4)):
        if w in (name, "all"):
            fn()
