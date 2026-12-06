"""Iteration 11: 11X1 recall of planted four-leaf formulas, 11X5 Koide relation with uncertainties."""
from __future__ import annotations

import math
import random
import sys

from seed import codata, meter

rows = codata.parse(codata.DEFAULT_PATH)


def section(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def x1():
    section("11X1 - recall curve for planted four-leaf formulas")
    rnd = random.Random(11)
    lv = meter.enumerate_levels([1.0], 3)
    A, B = lv[2], lv[2]
    planted = []
    while len(planted) < 20:
        (va, ea), (vb, eb) = rnd.choice(A), rnd.choice(B)
        for v, e in meter._combine(va, ea, vb, eb, False):
            if 1.2 < v < 5000 and meter._key(v) not in {meter._key(x[0]) for x in lv[1] + lv[2] + lv[3]}:
                planted.append((v, e)); break
    us = [1e-4, 1e-6, 1e-8, 1e-10]
    rnd2 = random.Random(12)
    meas = {u: [(v * (1 + u * rnd2.gauss(0, 1)), v) for v, _ in planted] for u in us}
    random_targets = [math.exp(rnd2.uniform(math.log(1.2), math.log(5000))) for _ in range(40)]
    levels = meter.enumerate_levels([m for u in us for m, _ in meas[u]] + random_targets, 4)
    print("levels:", {k: len(v) for k, v in levels.items()}, " (planted values are 4-leaf and not reachable with fewer)")
    print(f"\n{'u':>8}{'detection (p<.05)':>20}{'planted value among 5 closest':>32}{'false alarms':>16}")
    for u in us:
        det = rec = 0
        for m, true_v in meas[u]:
            cal = meter.calibrate(m, u, levels, n_null=1000, match_integer=True)
            det += cal.corrected_p < 0.05
            rec += any(abs(c[1] - true_v) / true_v < 1e-9 for c in cal.closest)
        fa = sum(meter.calibrate(t, u, levels, n_null=1000, match_integer=True).corrected_p < 0.05 for t in random_targets)
        print(f"{u:>8.0e}{det / 20:>20.0%}{rec / 20:>32.0%}{fa / 40:>16.1%}")


def x5():
    section("11X5 - Koide relation with propagated uncertainties")
    mu = rows["muon-electron mass ratio"]
    tau = rows["tau-electron mass ratio"] if "tau-electron mass ratio" in rows else None
    if tau is None:
        e_t = rows["electron-tau mass ratio"]
        t = 1 / e_t.value
        ut = t * e_t.relative_uncertainty
    else:
        t, ut = tau.value, tau.value * tau.relative_uncertainty
    m_mu, u_mu = mu.value, mu.value * mu.relative_uncertainty
    Q = lambda a, b, c: (a + b + c) / (math.sqrt(a) + math.sqrt(b) + math.sqrt(c)) ** 2
    q = Q(1.0, m_mu, t)
    h = 1e-6
    dq_dmu = (Q(1.0, m_mu * (1 + h), t) - Q(1.0, m_mu * (1 - h), t)) / (2 * m_mu * h)
    dq_dt = (Q(1.0, m_mu, t * (1 + h)) - Q(1.0, m_mu, t * (1 - h))) / (2 * t * h)
    uq = math.hypot(dq_dmu * u_mu, dq_dt * ut)
    print(f"m_mu/m_e = {m_mu:.6f} +- {u_mu:.2e};  m_tau/m_e = {t:.3f} +- {ut:.3f}")
    print(f"Q = {q:.8f} +- {uq:.2e};  2/3 = {2 / 3:.8f};  deviation {(q - 2 / 3) / uq:+.2f} sigma  (relative {(q / (2 / 3) - 1):+.1e})")
    # predicted tau from Q = 2/3 with the electron and muon: solve for x = sqrt(m_tau)
    a, b = 1.0, math.sqrt(m_mu)
    # Q = (1 + m_mu + x^2) / (1 + b + x)^2 = 2/3  ->  x^2 - 4 (1 + b) x + (1 + m_mu - ... ) solved numerically
    lo, hi = 10.0, 100.0
    f = lambda x: Q(1.0, m_mu, x * x) - 2 / 3
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    pred = ((lo + hi) / 2) ** 2
    dp = pred * 1e-6
    # propagate muon uncertainty into the prediction
    lo, hi = 10.0, 100.0
    f2 = lambda x: Q(1.0, m_mu * (1 + 1e-6), x * x) - 2 / 3
    for _ in range(200):
        mid = (lo + hi) / 2
        if f2(lo) * f2(mid) <= 0:
            hi = mid
        else:
            lo = mid
    pred2 = ((lo + hi) / 2) ** 2
    upred = abs(pred2 - pred) / 1e-6 * u_mu / m_mu * m_mu if False else abs(pred2 - pred) / (m_mu * 1e-6) * u_mu
    print(f"predicted m_tau/m_e from Q = 2/3: {pred:.3f} +- {upred:.3f};  measured {t:.3f} +- {ut:.3f};  difference {(t - pred) / math.hypot(upred, ut):+.2f} sigma")
    print(f"in MeV (m_e = {rows['electron mass energy equivalent in MeV'].value:.6f}): predicted {pred * rows['electron mass energy equivalent in MeV'].value:.3f}, measured {t * rows['electron mass energy equivalent in MeV'].value:.3f}")
    print(f"11X5 {'PASS' if abs(q - 2 / 3) <= 3 * uq else 'FAIL'}")


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "all"
    if w in ("x5", "all"): x5()
    if w in ("x1", "all"): x1()
