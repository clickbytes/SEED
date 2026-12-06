"""Iteration 104: running of alpha; gauge coupling unification test (SM vs MSSM)."""
from __future__ import annotations
import math
import numpy as np
from seed import codata
R = codata.parse()
pi = math.pi
a0inv = 137.035999178
a0 = 1 / a0inv
MZ, MW = 91.1876, 80.3692
ml = {"e": R["electron mass energy equivalent in MeV"].value / 1e3, "mu": R["muon mass energy equivalent in MeV"].value / 1e3, "tau": R["tau energy equivalent"].value / 1e3}
dlep = sum(a0 / (3 * pi) * (math.log(MZ**2 / m**2) - 5 / 3) for m in ml.values())
dhad = 0.02783
d_os = dlep + dhad
a_os_inv = a0inv * (1 - d_os)
d_ms = d_os + a0 / pi * (100 / 27 - 1 / 6 - 7 / 4 * math.log(MZ**2 / MW**2))
a_ms_inv = a0inv * (1 - d_ms)
print("1. alpha from 0 to M_Z")
for k, m in ml.items():
    print(f"   lepton {k:3s}: m = {m:.6g} GeV, contribution {a0 / (3 * pi) * (math.log(MZ**2 / m**2) - 5 / 3):.6f}")
print(f"   Delta alpha_lep (one loop) = {dlep:.6f}; Delta alpha_had (measured) = {dhad}")
print(f"   on-shell alpha(M_Z)^-1 = {a_os_inv:.3f};  MS-bar alpha-hat(M_Z)^-1 = {a_ms_inv:.3f}  vs PDG 127.930 +- 0.008: diff {a_ms_inv - 127.930:+.3f}; gate |diff| < 0.05: {abs(a_ms_inv - 127.930) < 0.05}")
print(f"   share of the change 137.036 -> {a_ms_inv:.2f} due to leptons {dlep / d_ms:.0%}, hadrons {dhad / d_ms:.0%}, scheme {1 - (dlep + dhad) / d_ms:.0%}")

B1 = {"SM": np.array([41 / 10, -19 / 6, -7]), "MSSM": np.array([33 / 5, 1, -3])}
B2 = {"SM": np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]),
      "MSSM": np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]])}
def inputs(ainv=127.930, s2=0.23129, als=0.1180):
    return np.array([3 / 5 * (1 - s2) * ainv, s2 * ainv, 1 / als])
def run(inv0, model, two_loop, MS=1000.0, tmax=math.log(1e19 / MZ), n=4000):
    t = np.linspace(0, tmax, n + 1); h = t[1] - t[0]
    y = inv0.copy(); out = [y.copy()]
    tS = math.log(MS / MZ)
    def f(ti, yi):
        m = "SM" if (model == "SM" or ti < tS) else "MSSM"
        a = 1 / yi
        d = -B1[m] / (2 * pi)
        if two_loop:
            d = d - (B2[m] @ a) / (8 * pi**2)
        return d
    for i in range(n):
        ti = t[i]
        k1 = f(ti, y); k2 = f(ti + h / 2, y + h / 2 * k1); k3 = f(ti + h / 2, y + h / 2 * k2); k4 = f(ti + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); out.append(y.copy())
    return t, np.array(out)
def gap(inv0, model, two_loop, MS=1000.0):
    t, Y = run(inv0, model, two_loop, MS)
    d12 = Y[:, 0] - Y[:, 1]
    i = np.where(np.sign(d12[:-1]) != np.sign(d12[1:]))[0]
    if len(i) == 0: return None, None, None
    i = i[0]; w = d12[i] / (d12[i] - d12[i + 1])
    tc = t[i] + w * (t[i + 1] - t[i]); Yc = Y[i] + w * (Y[i + 1] - Y[i])
    return MZ * math.exp(tc), Yc[2] - Yc[0], Yc[0]
print("\n2. Unification test: gap Delta = alpha_3^-1 - alpha_1^-1 where alpha_1 = alpha_2")
print(f"   inputs at M_Z: alpha_1^-1, alpha_2^-1, alpha_3^-1 = {np.round(inputs(), 3)}")
rng = np.random.default_rng(20261304)
for model in ("SM", "MSSM"):
    for two in (False, True):
        for MS in ((1000.0,) if model == "SM" else (1000.0, 500.0, 3000.0)):
            mu, D, a1 = gap(inputs(), model, two, MS)
            draws = []
            for _ in range(300 if two else 2000):
                _, Dd, _ = gap(inputs(rng.normal(127.930, 0.008), rng.normal(0.23129, 0.00004), rng.normal(0.1180, 0.0009)), model, two, MS)
                draws.append(Dd)
            sd = float(np.std(draws))
            verdict = "meet" if abs(D) < 2 * sd else ("near miss" if abs(D) < 1 else "miss")
            tag = f"{model}{'' if model == 'SM' else f' (M_S = {MS:.0f} GeV)'}, {'two' if two else 'one'}-loop"
            print(f"   {tag:38s}: alpha_1 = alpha_2 at {mu:.2e} GeV (alpha^-1 = {a1:.2f}); Delta = {D:+.3f} +- {sd:.3f} ({D / sd:+.1f} sigma) -> {verdict}")
