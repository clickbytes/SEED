"""Iteration 140: branch Lambda, steps L1 (who sets whom), L2 (full budget of lambda(M_Pl) = 0), L3 (strong form).
Plan: docs/iterations/iter-140.md. Uses rge134.py unchanged."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r  # noqa: E402

MU0, MPL, MPL_RED = 173.34, 1.22e19, 2.44e18
STEPS = 600
G1_0, G2_0 = math.sqrt(5 / 3) * 0.35830, 0.64779


def start(Mt, Mh, a3=0.1180):
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    return np.array(r.couplings(G1_0, G2_0, g3, yt, lam))


def flow(x0, mu1=MPL, loops=3, beta=None, steps=STEPS):
    """Vectorised RK4 in t = ln mu^2; x0 shape (5, n)."""
    beta = beta or (lambda x: r.beta(x, loops))
    x = np.array(x0, dtype=float)
    h = (2 * math.log(mu1) - 2 * math.log(MU0)) / steps
    with np.errstate(all="ignore"):
        for _ in range(steps):
            k1 = beta(x); k2 = beta(x + h / 2 * k1); k3 = beta(x + h / 2 * k2); k4 = beta(x + h * k3)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x


def lam_beta_planck(Mt, Mh, a3, mu1=MPL):
    Mt, Mh, a3 = np.broadcast_arrays(np.asarray(Mt, float), np.asarray(Mh, float), np.asarray(a3, float))
    x0 = np.array([start(t, h, a) for t, h, a in zip(Mt.ravel(), Mh.ravel(), a3.ravel())]).T
    x = flow(x0, mu1)
    return x[4], 2 * r.beta(x)[4]


def mt_crit(Mh, a3, mu1=MPL, iters=34):
    """Vectorised bisection: M_t with lambda(mu1) = 0."""
    Mh, a3 = np.broadcast_arrays(np.asarray(Mh, float), np.asarray(a3, float))
    lo, hi = np.full(Mh.shape, 150.0), np.full(Mh.shape, 200.0)
    for _ in range(iters):
        mid = (lo + hi) / 2
        lam, _ = lam_beta_planck(mid, Mh, a3, mu1)
        pos = lam > 0
        lo = np.where(pos, mid, lo); hi = np.where(pos, hi, mid)  # larger M_t lowers lambda(M_Pl)
    return (lo + hi) / 2


# ---------------- L-G0
x = r.run(r.couplings(G1_0, G2_0, 1.1666, 0.93690, 0.12604), MU0, MPL, 3, steps=4000)
got = [math.sqrt(x[0]), math.sqrt(x[1]), math.sqrt(x[2]), math.sqrt(x[3]), x[4]]
paper = [0.6154, 0.5055, 0.4873, 0.3825, -0.0143]
a_ok = all(abs(a - b) <= 0.001 for a, b in zip(got, paper))
print("L-G0(a) RC-G0 at M_Pl:", [round(v, 4) for v in got], "paper", paper, "-> met" if a_ok else "-> NOT MET")
Mt_obs, Mh_obs, a3_obs = 172.57, 125.20, 0.1180
Mtc0 = float(np.ravel(mt_crit(Mh_obs, a3_obs))[0])
b_ok = abs(Mtc0 - 171.0) <= 0.5
print(f"L-G0(b) critical M_t at M_h {Mh_obs}, alpha_s {a3_obs}: {Mtc0:.2f} GeV vs 171.0 -> {'met' if b_ok else 'NOT MET'}")
lam_o, beta_o = lam_beta_planck(Mt_obs, Mh_obs, a3_obs)
print(f"observed point: lambda(M_Pl) = {float(np.ravel(lam_o)[0]):+.5f}")

# ---------------- L1
names = ["g1", "g2", "g3", "y_t", "lambda"]
base0 = start(Mt_obs, Mh_obs, a3_obs)


def to_amp(x):  # squared couplings -> couplings (lambda as is)
    return np.array([math.sqrt(x[0]), math.sqrt(x[1]), math.sqrt(x[2]), math.sqrt(x[3]), x[4]])


def planck_amp(x0, loops, beta=None):
    return to_amp(flow(x0[:, None], MPL, loops, beta)[:, 0])


print("\nL1: response matrix R[i][j] = % change of coupling i at M_Pl per +1% of coupling j at M_t (rows: at M_Pl; columns: at M_t)")
R3 = None
for loops in (1, 2, 3):
    b = planck_amp(base0, loops)
    amp0 = to_amp(base0)
    R = np.zeros((5, 5))
    for j in range(5):
        x1 = base0.copy()
        if j < 4:
            x1[j] = (amp0[j] * 1.01) ** 2
        else:
            x1[4] = amp0[4] * 1.01
        p = planck_amp(x1, loops)
        for i in range(5):
            if i < 4:
                R[i, j] = 100 * (p[i] / b[i] - 1) / 1.0
            else:
                R[i, j] = 100 * (p[i] - b[i]) / abs(b[i]) / 1.0
    print(f"  {loops} loop(s):")
    for i in range(5):
        print("   ", f"{names[i]:7s}", "  ".join(f"{R[i, j]:+8.3f}" for j in range(5)), "   (columns g1 g2 g3 y_t lambda)")
    if loops == 3:
        R3 = R
x0 = base0.copy(); x0[4] = 0.0
p0 = planck_amp(x0, 3); b3 = planck_amp(base0, 3)
chg = [100 * (p0[i] / b3[i] - 1) for i in range(4)]
g1ok = all(abs(c) < 1 for c in chg[:3])
print("removal test (lambda(M_t) = 0, 3 loops): change at M_Pl of g1, g2, g3, y_t =", ", ".join(f"{c:+.4f}%" for c in chg))
print(f"L1-G1 (g1, g2, g3 each < 1%): {'met' if g1ok else 'NOT MET'}")
yt_col = abs(R3[4, 3])
print(f"L1-C(a) column y_t acting on lambda: {yt_col:.1f} (> 1 needed) -> {'ok' if yt_col > 1 else 'BLIND'}")


def toy_beta(x):
    b = r.beta(x, 3)
    b[2] = b[2] + x[2] ** 2 * r.K * 5 * x[4]
    return b


pt = planck_amp(base0, 3, toy_beta)
tchg = 100 * (planck_amp(x0, 3, toy_beta)[2] / pt[2] - 1)
print(f"L1-C(b) planted toy (term 5 K lambda g3^2 in the g3 beta): g3 change under the removal test {tchg:+.3f}% -> {'detected' if abs(tchg) > 1 else 'NOT detected'}")

# ---------------- L2
print("\nL2: full budget of lambda(M_Pl) = 0")


def crit_with(mu1=MPL, Mh=Mh_obs, a3=a3_obs):
    return float(np.ravel(mt_crit(Mh, a3, mu1))[0])


Mtc = Mtc0
d_as = (crit_with(a3=a3_obs + 0.0009) - crit_with(a3=a3_obs - 0.0009)) / 2
d_mh = (crit_with(Mh=Mh_obs + 0.11) - crit_with(Mh=Mh_obs - 0.11)) / 2
Mtc_red = crit_with(mu1=MPL_RED)
print(f"critical M_t = {Mtc:.2f} GeV; shift from alpha_s +-0.0009: {d_as:+.3f} GeV; from M_h +-0.11: {d_mh:+.3f} GeV; at the reduced Planck mass: {Mtc_red:.2f}")
SIG_TH = 0.3
defs = [("A PDG direct (MC) average", 172.57, 0.29, 0.5), ("B ATLAS+CMS combination (MC)", 172.52, 0.33, 0.5), ("C PDG cross-section (pole)", 172.4, 0.7, 0.0)]
Ts, Ts_red = [], []
for name, m, se, ss in defs:
    tot = math.sqrt(se ** 2 + ss ** 2 + SIG_TH ** 2 + d_as ** 2 + d_mh ** 2)
    T = abs(m - Mtc) / tot
    Tr = abs(m - Mtc_red) / tot
    Ts.append(T); Ts_red.append(Tr)
    print(f"  {name}: M_meas {m} +- {se}, scheme {ss}, theory {SIG_TH}; total sigma {tot:.2f}; T = {T:.2f}  (T at reduced Planck mass {Tr:.2f})")
tmin = min(Ts)
verdict = "H-L1 alive (T < 2 for at least one definition)" if tmin < 2 else ("rejected at M_Pl (T > 5 for all)" if min(Ts) > 5 else "strained (2 <= T <= 5 for all)")
print(f"L2-G1: min T = {tmin:.2f} -> {verdict}")
# the scale where lambda crosses zero at the critical top mass
lam_prof = flow(start(Mtc, Mh_obs, a3_obs)[:, None], MPL, 3, steps=60)
for mu in np.logspace(2.5, 19, 34):
    xs = flow(start(Mtc, Mh_obs, a3_obs)[:, None], mu, 3, steps=200)
    if mu > 1e3 and xs[4, 0] < 0:
        print(f"described: at M_t = {Mtc:.2f} lambda first negative at mu = {mu:.2e} GeV")
        break
else:
    print(f"described: at M_t = {Mtc:.2f} lambda stays non-negative up to the scan limit (touches zero near M_Pl)")

# ---------------- L3
print("\nL3: the strong form (lambda = beta = 0 at M_Pl)")
grid = np.arange(110.0, 150.0 + 1e-9, 0.25)


def double_point(a3):
    mtc = mt_crit(grid, a3)
    lam, beta = lam_beta_planck(mtc, grid, a3)
    i = int(np.argmin(np.abs(beta)))
    # linear interpolation of the sign change of beta for sub-grid resolution
    j = i if i + 1 < len(grid) and np.sign(beta[i]) != np.sign(beta[i + 1]) else max(i - 1, 0)
    if np.sign(beta[j]) != np.sign(beta[j + 1]):
        f = beta[j] / (beta[j] - beta[j + 1])
        return grid[j] + f * (grid[j + 1] - grid[j]), mtc[j] + f * (mtc[j + 1] - mtc[j]), i in (0, len(grid) - 1)
    return grid[i], mtc[i], i in (0, len(grid) - 1)


mh_d, mt_d, edge = double_point(a3_obs)
mh_p, _, _ = double_point(a3_obs + 0.0009); mh_m, _, _ = double_point(a3_obs - 0.0009)
d_mh_as = (mh_p - mh_m) / 2
sig = math.sqrt(0.11 ** 2 + d_mh_as ** 2 + 1.5 ** 2)
dMh = mh_d - Mh_obs
print(f"doubly critical point: M_t = {mt_d:.2f}, M_h = {mh_d:.2f} GeV (grid edge: {edge}); dM_h/dalpha_s shift for +-0.0009: {d_mh_as:+.2f} GeV")
print(f"miss in M_h = {dMh:.2f} GeV; sigma = sqrt(0.11^2 + {d_mh_as:.2f}^2 + 1.5^2) = {sig:.2f}; ratio {dMh / sig:.2f}; Froggatt-Nielsen 135 +- 9 is {abs(135 - Mh_obs) / 9:.2f} sigma from the observed M_h")
print(f"L3-G1 (ratio above 3): {'met: H-L2 excluded' if dMh / sig > 3 else 'NOT MET'}")
