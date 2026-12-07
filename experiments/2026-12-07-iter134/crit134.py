"""Iteration 134: how close is the observed Higgs to criticality at the Planck scale, against two priors for (M_t, M_h)."""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rge134 as r  # noqa: E402

MU0, MPL = 173.34, 1.22e19
N = 20000
STEPS = 600

# RC-G0: instrument against the paper
x = r.run(r.couplings(math.sqrt(5 / 3) * 0.35830, 0.64779, 1.1666, 0.93690, 0.12604), MU0, MPL, 3, steps=4000)
got = [math.sqrt(x[0]), math.sqrt(x[1]), math.sqrt(x[2]), math.sqrt(x[3]), x[4]]
paper = [0.6154, 0.5055, 0.4873, 0.3825, -0.0143]
ok = all(abs(a - b) <= 0.001 for a, b in zip(got, paper))
print("RC-G0 instrument at M_Pl (g1, g2, g3, y_t, lambda):", [round(v, 4) for v in got], "paper", paper, "->", "met" if ok else "NOT MET")


def start(Mt, Mh, a3=0.1180):
    """Couplings at mu = 173.34 GeV, matching of the plan: y_t scales with M_t, lambda with M_h^2 (exact at the paper's
    reference point); alpha_s enters y_t and g3 through the paper's linear coefficients (a constant shift for all draws);
    gauge couplings at their reference values."""
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    return np.array(r.couplings(math.sqrt(5 / 3) * 0.35830, 0.64779, g3, yt, lam))


def run_many(x0):
    """Vectorised RK4 to M_Pl; blow-ups (any squared coupling above (4 pi)^2 or non-finite) are flagged."""
    x = np.array(x0, dtype=float)
    t0, t1 = 2 * math.log(MU0), 2 * math.log(MPL)
    h = (t1 - t0) / STEPS
    bad = np.zeros(x.shape[1], dtype=bool)
    with np.errstate(all="ignore"):
        for _ in range(STEPS):
            k1 = r.beta(x); k2 = r.beta(x + h / 2 * k1); k3 = r.beta(x + h / 2 * k2); k4 = r.beta(x + h * k3)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            bad |= ~np.all(np.isfinite(x), axis=0) | np.any(np.abs(x[:4]) > (4 * math.pi) ** 2, axis=0) | (np.abs(x[4]) > 4 * math.pi)
            x[:, bad] = 0.0
    lam = x[4]; beta = np.array([r.beta_lambda_dlnmu(x[:, i]) for i in range(x.shape[1])]) if x.shape[1] < 50 else 2 * r.beta(x)[4]
    lam[bad] = np.inf; beta[bad] = np.inf
    return lam, beta, bad


# observed point (PDG)
Mt_o, Mh_o, a3_o = 172.57, 125.20, 0.1180
xo = start(Mt_o, Mh_o, a3_o)
lam_o, beta_o, _ = run_many(xo[:, None])
lam_o, beta_o = float(lam_o[0]), float(beta_o[0])
print(f"observed (M_t {Mt_o}, M_h {Mh_o}, alpha_s {a3_o}): lambda(M_Pl) = {lam_o:+.5f}, beta_lambda(M_Pl) = {beta_o:+.6f} (d/d ln mu)", flush=True)

# described: M_t that makes lambda(M_Pl) = 0; the doubly critical point
def lam_pl_many(Mt, Mh):
    l, b, _ = run_many(np.stack([start(x, y, a3_o) for x, y in zip(Mt, Mh)], axis=1)); return l, b


def mt_critical(Mh, lo=150.0, hi=200.0, iters=30):
    """Vectorised bisection: the M_t that makes lambda(M_Pl) = 0 for each M_h."""
    Mh = np.atleast_1d(np.asarray(Mh, dtype=float)); lo = np.full_like(Mh, lo); hi = np.full_like(Mh, hi)
    for _ in range(iters):
        mid = (lo + hi) / 2
        l, _ = lam_pl_many(mid, Mh)
        up = l > 0; lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
    return (lo + hi) / 2


Mt_c = float(mt_critical([Mh_o])[0])
print(f"described: lambda(M_Pl) = 0 needs M_t = {Mt_c:.2f} GeV at M_h = {Mh_o} (PDG M_t {Mt_o} +- 0.29: {abs(Mt_c - Mt_o) / 0.29:.1f} sigma experimental); Buttazzo's linear formula: 171.0", flush=True)
grid = np.arange(110, 150.01, 0.25)
mtc = mt_critical(grid)
_, bb = lam_pl_many(mtc, grid)
i = int(np.argmin(np.abs(bb)))
print(f"described: on the line lambda(M_Pl) = 0 the smallest |beta(M_Pl)| is at M_t = {mtc[i]:.2f}, M_h = {grid[i]:.2f} GeV (beta {bb[i]:+.6f}; grid 110-150 GeV in steps of 0.25; at the grid edge: {i in (0, len(grid) - 1)}); observed M_t {Mt_o}, M_h {Mh_o}", flush=True)

# the null
rng = np.random.default_rng(2026134)
for name, draw in (("P1 uniform [50, 300] GeV", lambda n: rng.uniform(50, 300, size=(2, n))),
                   ("P2 log-uniform [10, 1000] GeV", lambda n: np.exp(rng.uniform(math.log(10), math.log(1000), size=(2, n))))):
    t = time.time()
    Mt, Mh = draw(N)
    lam, beta, bad = run_many(np.stack([start(a, b) for a, b in zip(Mt, Mh)], axis=1))
    c1 = np.abs(lam) <= abs(lam_o); c2 = np.abs(beta) <= abs(beta_o); both = c1 & c2
    k = int(both.sum()); p = (1 + k) / (N + 1)
    gate = "RC-G1" if name.startswith("P1") else "RC-G2"
    print(f"{name}: {N} draws ({int(bad.sum())} blow up before M_Pl); |lambda| <= observed: {int(c1.sum())}; |beta| <= observed: {int(c2.sum())}; both: {k}; "
          f"p = {p:.5f}; -log2 p = {-math.log2(p):.1f} bits; {gate} (p < 0.01): {'met' if p < 0.01 else 'not met'}; time {time.time() - t:.0f} s", flush=True)
