"""Iteration 142: one-seed integer-charge family on nine charged-fermion masses. Plan: docs/iterations/iter-142.md."""
import math
import numpy as np

MASSES_MEV = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.93, "u": 2.16, "d": 4.70, "s": 93.5,
              "c": 1273.0, "b": 4183.0, "t": 172570.0}
S_GRID = np.arange(1.2, 3.0 + 1e-9, 0.001)
NC = 200


def q_stat(lnm):
    best = (9.0, None, None)
    for s in S_GRID:
        c = np.arange(NC) * (s / NC)
        r = (c[:, None] - lnm[None, :]) / s
        r = r - np.round(r)
        rms = np.sqrt((r ** 2).mean(axis=1))
        i = int(np.argmin(rms))
        if rms[i] < best[0]:
            best = (float(rms[i]), float(s), float(c[i]))
    return best


lnm = np.log(np.array(list(MASSES_MEV.values())))
q_obs, s_obs, c_obs = q_stat(lnm)
n = np.round((c_obs - lnm) / s_obs).astype(int)
print(f"observed: Q = {q_obs:.4f} at s = {s_obs:.3f} (epsilon = {math.exp(-s_obs):.3f}), c = {c_obs:.3f}")
print("charges n_i:", dict(zip(MASSES_MEV, (-n).tolist())), f"spread {int(n.max() - n.min())}; cost about {sum(math.log2(max(abs(int(x)) + 1, 2)) for x in n):.1f} bits")

rng = np.random.default_rng(2026142)
# S-G0 planted
pl_ok = 0
for _ in range(20):
    ni = rng.integers(0, 9, 9)
    pl = 5.0 - 2.0 * ni + rng.normal(0, 0.03, 9)
    q, s, _ = q_stat(pl)
    pl_ok += (q < 0.05) and (min(abs(s - 2.0 / k) for k in (1, 2)) < 0.05)
print(f"S-G0 planted (20 sets, noise 0.03): {pl_ok}/20 recovered (Q < 0.05 and s near 2 or 1) -> {'met' if pl_ok >= 18 else 'NOT MET'}")

lo, hi = lnm.min(), lnm.max()
N = 5000
qs = np.empty(N)
for k in range(N):
    inner = rng.uniform(lo, hi, 7)
    qs[k] = q_stat(np.concatenate([[lo, hi], inner]))[0]
ge = int((qs <= q_obs).sum())
p = (1 + ge) / (N + 1)
print(f"S-G1 null: {N} sets; null Q mean {qs.mean():.4f}, 1st percentile {np.percentile(qs, 1):.4f}; draws with Q <= observed: {ge}; p = {p:.4f}; gate {'met' if p < 0.01 else 'not met'}")
