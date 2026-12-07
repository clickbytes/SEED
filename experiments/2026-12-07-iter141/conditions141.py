"""Iteration 141: do four independent Planck-scale conditions pick the same point? Plan: docs/iterations/iter-141.md."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r  # noqa: E402

MU0, MPL, STEPS, N, TAU = 173.34, 1.22e19, 600, 20000, 0.0136
G1_0, G2_0 = math.sqrt(5 / 3) * 0.35830, 0.64779


def start(Mt, Mh, a3=0.1180):
    lam = 0.12604 * (np.asarray(Mh) / 125.15) ** 2
    yt = 0.93690 * (np.asarray(Mt) / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    n = np.broadcast(Mt, Mh).size
    return np.array([np.full(n, G1_0 ** 2), np.full(n, G2_0 ** 2), np.full(n, g3 ** 2), np.broadcast_to(yt ** 2, n), np.broadcast_to(lam, n)], dtype=float)


def to_planck(x0):
    x = np.array(x0, dtype=float)
    h = (2 * math.log(MPL) - 2 * math.log(MU0)) / STEPS
    bad = np.zeros(x.shape[1], dtype=bool)
    with np.errstate(all="ignore"):
        for _ in range(STEPS):
            k1 = r.beta(x); k2 = r.beta(x + h / 2 * k1); k3 = r.beta(x + h / 2 * k2); k4 = r.beta(x + h * k3)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            bad |= ~np.all(np.isfinite(x), axis=0) | np.any(np.abs(x[:4]) > (4 * math.pi) ** 2, axis=0) | (np.abs(x[4]) > 4 * math.pi)
            x[:, bad] = 0.0
    return x, bad


def targets(x):
    """lambda values asked for by the conditions, given the other couplings (columns of x)."""
    G1, G2, G3, Y, L = x
    c1 = np.zeros_like(L)
    c2 = (6 * Y - 9 / 4 * G2 - 9 / 20 * G1) / 6
    c5 = (-6 * Y + 9 / 2 * G2 + 9 / 10 * G1) / 12
    # C3: one-loop beta_lambda = 0: 12 L^2 + L (6Y - 9/2 G2 - 9/10 G1) + (-3 Y^2 + 9/16 G2^2 + 27/400 G1^2 + 9/40 G2 G1) = 0
    a, b = 12.0, 6 * Y - 9 / 2 * G2 - 9 / 10 * G1
    c = -3 * Y ** 2 + 9 / 16 * G2 ** 2 + 27 / 400 * G1 ** 2 + 9 / 40 * G2 * G1
    disc = b ** 2 - 4 * a * c
    with np.errstate(all="ignore"):
        s = np.sqrt(disc)
        r1, r2 = (-b + s) / (2 * a), (-b - s) / (2 * a)
        c3 = np.where(np.abs(r1) <= np.abs(r2), r1, r2)
    c3 = np.where(disc >= 0, c3, np.nan)
    return np.array([c1, c2, c3, c5])


def count(x, bad, tau=TAU):
    t = targets(x)
    met = np.abs(x[4][None, :] - t) <= tau
    met &= ~np.isnan(t) & ~bad[None, :]
    return met.sum(axis=0), met


# P-G0
x = np.array(r.run(r.couplings(G1_0, G2_0, 1.1666, 0.93690, 0.12604), MU0, MPL, 3, steps=4000))
got = [math.sqrt(x[0]), math.sqrt(x[1]), math.sqrt(x[2]), math.sqrt(x[3]), x[4]]
paper = [0.6154, 0.5055, 0.4873, 0.3825, -0.0143]
print("P-G0 RC-G0:", [round(float(v), 4) for v in got], "paper", paper, "-> met" if all(abs(a - b) <= 0.001 for a, b in zip(got, paper)) else "-> NOT MET")
xd, bd = to_planck(start(174.25, 131.97))
td = targets(xd); ld = xd[4][0]
print(f"P-G0 at the doubly critical point: lambda {ld:+.5f}, lambda asked by C1 {td[0][0]:+.5f}, by C3 {td[2][0]:+.5f} -> {'met' if abs(ld - td[0][0]) <= 0.002 and abs(ld - td[2][0]) <= 0.002 else 'NOT MET'}")

xo, bo = to_planck(start(172.57, 125.20))
to = targets(xo)
names = ["C1 lambda=0", "C2 Veltman", "C3 beta=0 (1 loop)", "C5 gamma_m=0"]
Ko, meto = count(xo, bo)
print(f"observed point: lambda(M_Pl) = {xo[4][0]:+.5f}")
for i, n in enumerate(names):
    print(f"  {n}: asks lambda = {to[i][0]:+.5f}, distance {abs(xo[4][0] - to[i][0]):.5f}, tau {TAU} -> {'met' if meto[i][0] else 'not met'}")
K_obs = int(Ko[0])
K_half = int(count(xo, bo, TAU / 2)[0][0])
print(f"K_obs = {K_obs} of 4 (tau {TAU}); with tau/2: {K_half}")

# described: top mass at which each condition is met at M_h 125.20 (grid of M_t)
mts = np.arange(166.0, 178.0001, 0.05)
xs, bs = to_planck(start(mts, 125.20))
ts = targets(xs)
for i, n in enumerate(names):
    dist = np.abs(xs[4] - ts[i]); dist[bs] = np.inf
    print(f"described: {n} is closest to the measured Higgs mass at M_t = {mts[int(np.argmin(dist))]:.2f} GeV (distance {dist.min():.5f})")

# null
rng = np.random.default_rng(2026141)
for label, lo, hi, log in [("P1 uniform [50, 300] GeV", 50, 300, False), ("P2 log-uniform [10, 1000] GeV", 10, 1000, True)]:
    if log:
        Mt = np.exp(rng.uniform(math.log(lo), math.log(hi), N)); Mh = np.exp(rng.uniform(math.log(lo), math.log(hi), N))
    else:
        Mt = rng.uniform(lo, hi, N); Mh = rng.uniform(lo, hi, N)
    x, bad = to_planck(start(Mt, Mh))
    K, _ = count(x, bad)
    hist = [int((K == k).sum()) for k in range(5)]
    ge = int((K >= K_obs).sum())
    p = (1 + ge) / (N + 1)
    ge2 = int((count(x, bad, TAU / 2)[0] >= K_half).sum())
    print(f"{label}: {N} draws ({int(bad.sum())} blow up); K histogram 0..4 = {hist}; K >= {K_obs}: {ge}; p = {p:.5f}; -log2 p = {-math.log2(p):.1f}; gate {'met' if p < 0.01 else 'not met'}; described (tau/2, K >= {K_half}): {ge2}")
