"""Iteration 12: 12Y1 fraction-matched meter, 12Y2 look-elsewhere of the Koide relation."""
from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction

import numpy as np

from seed import codata, meter


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def y2(tol=9.2e-6):
    section("12Y2 - how often does a random hierarchical triple satisfy some Koide-family relation?")
    rng = np.random.default_rng(20261214)
    N = 200_000
    m = np.stack([np.ones(N), np.exp(rng.uniform(math.log(100), math.log(400), N)),
                  np.exp(rng.uniform(math.log(1500), math.log(6000), N))], axis=1)
    fam = [(1, 0.5), (1, 1 / 3), (2, 1), (2, 0.5), (0.5, 0.25), (3, 1)]
    fracs = sorted({Fraction(p, q) for q in range(1, 10) for p in range(1, 10 * q)})
    any_hit = np.zeros(N, dtype=bool)
    per = {}
    for a, b in fam:
        Q = (m**a).sum(axis=1) / ((m**b).sum(axis=1)) ** (a / b)
        lo, hi = np.percentile(Q, [0.1, 99.9])
        targets = [float(f) for f in fracs if lo <= float(f) <= hi]
        hit = np.zeros(N, dtype=bool)
        for t in targets:
            hit |= np.abs(Q / t - 1) < tol
        per[(a, b)] = (hit.mean(), len(targets), (round(lo, 3), round(hi, 3)))
        any_hit |= hit
    for k, (h, n, rg) in per.items():
        print(f"  Q({k[0]:.3g}, {k[1]:.3g}): range of Q {rg}, {n} fractions, hit share {h:.3%}")
    share = any_hit.mean()
    se = math.sqrt(share * (1 - share) / N)
    print(f"\nshare of random triples with at least one family member within {tol:.1e} of a fraction with denominator <= 9: {share:.3%} +- {se:.3%}")
    print("the actual charged-lepton triple hits through Q(1, 1/2) = 2/3 (relative deviation -9.2e-6)")
    ok = 0.002 <= share <= 0.05
    print(f"prediction (0.2% to 5%): {'confirmed' if ok else 'violated'}")


def y1():
    section("12Y1 - fraction-matched null on the precise ratios and pairwise forms")
    rows = codata.parse(codata.DEFAULT_PATH)
    def fold(v): return v if v >= 1 else 1 / v
    cand = {}
    for name, r in rows.items():
        if r.unit.strip() not in ("1", "") or r.exact or ("ratio" not in name.lower() and "fine-structure" not in name.lower()):
            continue
        if r.value <= 0 or r.relative_uncertainty > 1e-6:
            continue
        v = fold(r.value)
        if 1.2 <= v <= 5000:
            cand[name] = (v, r.relative_uncertainty)
    uniq, seen = [], []
    for name, (v, u) in sorted(cand.items(), key=lambda kv: kv[1][1]):
        if any(abs(v - w) / w < 1e-6 for w in seen):
            continue
        seen.append(v); uniq.append((name, v, u))
    base = {"1/alpha": ("fine-structure constant", True), "m_p/m_e": ("proton-electron mass ratio", False),
            "m_mu/m_e": ("muon-electron mass ratio", False), "mu_p/mu_N": ("proton mag. mom. to nuclear magneton ratio", False),
            "mu_n/mu_N": ("neutron mag. mom. to nuclear magneton ratio", False), "m_n/m_p": ("neutron-proton mass ratio", False)}
    vals = {k: ((abs(1 / rows[n].value) if inv else abs(rows[n].value)), rows[n].relative_uncertainty) for k, (n, inv) in base.items()}
    pw = []
    def add(name, v, u):
        v = fold(v)
        if 1.2 <= v <= 5000 and not any(abs(v - w) / w < 1e-6 for w in seen):
            seen.append(v); pw.append((name, v, u))
    for (a, (va, ua)), (b, (vb, ub)) in itertools.combinations(vals.items(), 2):
        u = math.hypot(ua, ub); add(f"{a} * {b}", va * vb, u); add(f"{a} / {b}", va / vb, u)
    for a, (va, ua) in vals.items():
        add(f"({a})^2", va * va, 2 * ua)
    targets = uniq + pw
    levels = meter.enumerate_levels([v for _, v, _ in targets], 4)
    flagged = 0
    print(f"{'target':<46}{'value':>13}{'p plain':>9}{'p int':>7}{'p rat':>7}")
    changed = []
    nom = {"plain": 0, "int": 0, "rat": 0}
    for name, v, u in targets:
        a = meter.calibrate(v, u, levels, n_null=1000).corrected_p
        b = meter.calibrate(v, u, levels, n_null=1000, match_integer=True).corrected_p
        c = meter.calibrate(v, u, levels, n_null=1000, match_rational=True).corrected_p
        nom["plain"] += a < 0.05; nom["int"] += b < 0.05; nom["rat"] += c < 0.05
        if min(a, b, c) < 0.05 or abs(b - c) > 0.1:
            print(f"{name[:45]:<46}{v:>13.6f}{a:>9.3f}{b:>7.3f}{c:>7.3f}")
    print(f"\n{len(targets)} targets; nominal hits (p < 0.05): plain {nom['plain']}, integer-matched {nom['int']}, fraction-matched {nom['rat']}; expected by chance about {0.05 * len(targets):.1f}")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    if w in ("y2", "all"): y2()
    if w in ("y2b", "all"):
        print("\n--- 3-sigma tolerance (3 x 6.6e-6 / (2/3) = 3.0e-5), a tolerance fixed by the measurement, not by the observed deviation ---")
        y2(tol=3.0e-5)
    if w in ("y1", "all"): y1()
