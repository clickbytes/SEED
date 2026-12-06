"""Iteration 10: meter v2 (near-integer matched null, sigma rule) and pairwise relations between constants."""
from __future__ import annotations

import itertools
import sys

from seed import codata, meter

rows = codata.parse(codata.DEFAULT_PATH)


def fold(v):
    v = v if v >= 1 else 1 / v
    return v


def scan(targets, label):
    levels = meter.enumerate_levels([v for _, v, _ in targets], 4)
    print(f"{label}: {len(targets)} targets; levels {({k: len(x) for k, x in levels.items()})}")
    print(f"\n{'target':<46}{'value':>13}{'rel.unc':>9}{'p plain':>9}{'p v2':>7}  closest formula (sigma)")
    n_cand = n_p = 0
    for name, v, u in targets:
        c0 = meter.calibrate(v, u, levels, n_null=1000)
        c1 = meter.calibrate(v, u, levels, n_null=1000, match_integer=True)
        form = c1.closest[0] if c1.closest else ("", 0, 1.0)
        sig = form[2] / u
        cand = sig <= 3
        n_cand += cand
        n_p += c1.corrected_p < 0.05
        print(f"{name[:45]:<46}{v:>13.6f}{u:>9.1e}{c0.corrected_p:>9.3f}{c1.corrected_p:>7.3f}  {form[0]} ({sig:.0e}){'  CANDIDATE' if cand else ''}")
    print(f"\n{label}: corrected p < 0.05 (v2): {n_p}/{len(targets)}; formulas within 3 sigma: {n_cand}")


def w1():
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
        seen.append(v)
        uniq.append((name, v, u))
    scan(uniq, "10W1 precise ratios (<= 1e-6)")


def w3():
    base = {
        "1/alpha": ("fine-structure constant", True),
        "m_p/m_e": ("proton-electron mass ratio", False),
        "m_mu/m_e": ("muon-electron mass ratio", False),
        "mu_p/mu_N": ("proton mag. mom. to nuclear magneton ratio", False),
        "mu_n/mu_N": ("neutron mag. mom. to nuclear magneton ratio", False),
        "m_n/m_p": ("neutron-proton mass ratio", False),
    }
    vals = {}
    for k, (name, inv) in base.items():
        r = rows.get(name)
        if r is None:
            print("missing", name); continue
        vals[k] = (abs(1 / r.value) if inv else abs(r.value), r.relative_uncertainty)
    print("base:", {k: (round(v, 6), f"{u:.1e}") for k, (v, u) in vals.items()})
    tg, seen = [], []
    def add(name, v, u):
        v = fold(v)
        if not (1.2 <= v <= 5000) or any(abs(v - w) / w < 1e-6 for w in seen):
            return
        seen.append(v); tg.append((name, v, u))
    for (a, (va, ua)), (b, (vb, ub)) in itertools.combinations(vals.items(), 2):
        u = (ua**2 + ub**2) ** 0.5
        add(f"{a} * {b}", va * vb, u)
        add(f"{a} / {b}", va / vb, u)
    for a, (va, ua) in vals.items():
        add(f"({a})^2", va * va, 2 * ua)
    scan(tg, "10W3 pairwise relations")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    if w in ("w1", "all"): w1()
    if w in ("w3", "all"): print(); w3()
