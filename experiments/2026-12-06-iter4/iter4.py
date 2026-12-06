"""Iteration 4: 4Q1 level order, 4Q2 Woods-Saxon, 4Q3 like-for-like exponent null."""
from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction

import numpy as np
import sympy as sp

from seed import analogy
from seed.atlas import shells
from seed.corpus import load
from seed.symbols import REGISTRY

RNG = np.random.default_rng(20261209)


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def q1():
    section("4Q1 - n + alpha*l ordering vs the Madelung order")
    sub = [(n, l) for n in range(1, 8) for l in range(0, min(n, 4))]
    mad = sorted(sub, key=lambda nl: (nl[0] + nl[1], nl[0]))
    ok = []
    alphas = np.linspace(0, 2, 2001)
    for a in alphas:
        o = sorted(sub, key=lambda nl: (nl[0] + a * nl[1], nl[0]))
        ok.append(o == mad)
    ok = np.array(ok)
    if ok.any():
        idx = np.flatnonzero(ok)
        print(f"alpha giving exactly the Madelung order: [{alphas[idx[0]]:.3f}, {alphas[idx[-1]]:.3f}]"
              f" ({ok.mean():.1%} of [0, 2]); contiguous: {bool(np.all(np.diff(idx) == 1))}")
    else:
        print("no alpha reproduces the order")
    # excluding exact ties, which alpha = 1 hits (n + l equal): generic interval
    gen = [a for a, k in zip(alphas, ok) if k and abs(a - 1) > 1e-9]
    print(f"generic (non-tie) alphas that work: {len(gen)} of {len(alphas)}")
    print(f"  at alpha = 1 the rule is Madelung with the tie-break 'lower n first' (a second rule)")


# ---- Woods-Saxon, neutrons, A = 208 -------------------------------------
HB2M = 20.735           # hbar^2 / 2m for a nucleon, MeV fm^2


def ws_levels(C, V0=44.0, r0=1.27, a=0.67, A=208, N=900, rmax=18.0):
    R = r0 * A ** (1 / 3)
    r = np.linspace(rmax / N, rmax, N)
    h = r[1] - r[0]
    f = 1 / (1 + np.exp((r - R) / a))
    dfdr = -f * (1 - f) / a
    out = []
    for l in range(0, 8):
        for two_j in ((2 * l + 1, 2 * l - 1) if l else (1,)):
            ls = (l if two_j == 2 * l + 1 else -(l + 1)) / 2
            diag = 2 * HB2M / h**2 + HB2M * l * (l + 1) / r**2 - V0 * f + C * ls * dfdr / r
            off = -HB2M / h**2 * np.ones(N - 1)
            Hm = np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)
            ev = np.linalg.eigvalsh(Hm)
            for e in ev[ev < 0]:
                out.append((float(e), two_j + 1))
    return sorted(out)


def q2():
    section("4Q2 - Woods-Saxon neutron levels, A = 208, closures = gap >= 3 x median gap")
    target = set(shells.REAL_MAGIC)
    best = (-9, None, None)
    exact = []
    for C in np.linspace(0, 40, 41):
        lv = ws_levels(float(C))
        cum, gaps = 0, []
        for (e1, d1), (e2, _) in zip(lv, lv[1:]):
            cum += d1
            gaps.append((e2 - e1, cum))
        if not gaps:
            continue
        med = float(np.median([g for g, _ in gaps]))
        cl = {n for g, n in gaps if g >= 3 * med}
        score = len(cl & target) - 0.5 * len(cl - target)
        if cl == target:
            exact.append(float(C))
        if score > best[0]:
            best = (score, float(C), sorted(cl))
        if C in (0.0, 10.0, 20.0, 30.0, 40.0):
            print(f"  C = {C:>4.0f}: {len(lv)} bound levels, closures {sorted(cl)}")
    print(f"exact set at C in {exact if exact else 'none of the scanned values'}")
    print(f"best: C = {best[1]}, closures {best[2]}")
    print(f"4Q2 {'PASS' if exact else 'FAIL'}")


def q3():
    section("4Q3 - like-for-like exponent null (same number of exponents per equation)")
    ks = []
    cexp = []
    for eq in load():
        f = analogy.power_form(eq)
        if f:
            ks.append(len(f[1]))
            cexp.extend(f[1])
    ci = np.mean([(2 * e).denominator == 1 for e in cexp])
    c1 = np.mean([abs(e) == 1 for e in cexp])
    vec = {s.name: [Fraction(x) for x in s.dimension.exponents] for s in REGISTRY}
    nonzero = [n for n in vec if any(vec[n])]
    vals = []
    got = 0
    while got < 3000:
        k = ks[int(RNG.integers(len(ks)))] + 1       # symbols = exponents + the left side
        if k < 2:
            continue
        pick = list(RNG.choice(nonzero, size=k, replace=False))
        M = sp.Matrix([[vec[n][i] for n in pick] for i in range(len(vec[pick[0]]))])
        ns = M.nullspace()
        if len(ns) != 1 or ns[0][0] == 0:
            continue
        v = ns[0] / ns[0][0]
        got += 1
        vals.extend(Fraction(int(x.p), int(x.q)) for x in v[1:])
    ni = np.mean([(2 * e).denominator == 1 for e in vals])
    n1 = np.mean([abs(e) == 1 for e in vals])
    print(f"corpus: {len(cexp)} exponents, integer/half-integer {ci:.1%}, +-1 {c1:.1%}")
    print(f"null  : {len(vals)} exponents ({got} monomials), integer/half-integer {ni:.1%}, +-1 {n1:.1%}")
    print("note: null monomials can have zero-exponent partners dropped differently; this is a rough match, not a model of how laws are written.")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("q1", q1), ("q2", q2), ("q3", q3)):
        if w in (name, "all"):
            fn()
