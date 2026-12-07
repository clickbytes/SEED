"""Iteration 147: the sealed envelope. Plan: docs/iterations/iter-147.md."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter146"))
import match146 as m  # noqa: E402  (prints its own output first; kept for the record)

print("\n--- iteration 147 ---")
# E2: alpha_s at which lambda(M_Pl) = 0 at a given top mass
Mh, MW = 125.20, 80.3692


def as_crit(Mt, lo=0.105, hi=0.135):
    f_lo = m.lam_planck(Mt, Mh, lo, MW)
    for _ in range(30):
        mid = (lo + hi) / 2
        if (m.lam_planck(Mt, Mh, mid, MW) > 0) == (f_lo > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


for name, Mt in [("A PDG direct", 172.57), ("C cross-section", 172.4)]:
    a = as_crit(Mt)
    print(f"E2 {name} M_t {Mt}: alpha_s for lambda(M_Pl) = 0 is {a:.5f}; world average 0.1180 +- 0.0009 -> {(a - 0.1180) / 0.0009:+.1f} sigma (input error only)")
a170 = as_crit(170.97)
print(f"E-G0: alpha_s at M_t 170.97 is {a170:.5f} (should be 0.1180 within the bisection): {'met' if abs(a170 - 0.1180) < 0.00015 else 'NOT MET'}")

# E3: Koide
me, dme = 0.51099895000, 0.00000000015
mmu, dmmu = 105.6583755, 0.0000023


def koide_tau(me, mmu):
    a = math.sqrt(me) + math.sqrt(mmu)
    S = me + mmu
    x = 2 * a + math.sqrt(6 * a * a - 3 * S)
    return x * x


mt = koide_tau(me, mmu)
d = math.hypot(koide_tau(me + dme, mmu) - mt, koide_tau(me, mmu + dmmu) - mt)
Q = (me + mmu + mt) / (math.sqrt(me) + math.sqrt(mmu) + math.sqrt(mt)) ** 2
print(f"E3 Koide: m_tau = {mt:.4f} +- {d:.4f} MeV (Q check {Q:.10f}); measured 1776.93 +- 0.09 -> {(1776.93 - mt) / 0.09:+.2f} sigma")
print(f"K-G0: within 0.1 MeV of 1776.97 -> {'met' if abs(mt - 1776.97) <= 0.1 else 'NOT MET'}")
