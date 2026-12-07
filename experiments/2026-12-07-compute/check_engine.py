"""Checks and speed of the batched running engine seed.rgegpu (docs/compute.md sections 3 and 4).

Run from the repository root: .venv\\Scripts\\python.exe experiments/2026-12-07-compute/check_engine.py
Needs src/seed/rgegpu/rgegpu.dll (src/seed/rgegpu/build.bat). Timings depend on the machine and its load.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from seed import rgegpu as G  # noqa: E402

r = G.load_rge134()
lib = G.gpu()
if lib is None:
    sys.exit("rgegpu.dll is not built or no GPU answers: run src/seed/rgegpu/build.bat")
print("device:", lib.device)

print("\n== 1. reference point of Buttazzo et al. (M_t 173.34, M_h 125.15, alpha_s 0.1184, M_W 80.384); paper: -0.0143 ==")
x0 = G.start(173.34, 125.15, 0.1184, 80.384)
g = G.run(x0, 173.34, steps=800, device="gpu")
c = G.run(x0, 173.34, steps=800, device="cpu")
s = r.run(x0[0], 173.34, G.MPL, steps=800)
print(f"   lambda(M_Pl): gpu float64 {g['x'][0, 4]:+.15f}; numpy {c['x'][0, 4]:+.15f}; rge134.run {s[4]:+.15f}")
print(f"   instability scale: gpu {g['mu_cross'][0]:.6e} GeV; numpy {c['mu_cross'][0]:.6e} GeV")

print("\n== 2. GPU float64 against the numpy path, 2,000 random draws (M_t 168-178, M_h 123-128, alpha_s 0.114-0.122, M_W 80.30-80.45) ==")
rng = np.random.default_rng(1)
n = 2000
Mt = rng.uniform(168, 178, n)
X = G.start(Mt, rng.uniform(123, 128, n), rng.uniform(0.114, 0.122, n), rng.uniform(80.3, 80.45, n))
for loops in (1, 2, 3):
    g = G.run(X, Mt, steps=800, loops=loops, device="gpu")
    c = G.run(X, Mt, steps=800, loops=loops, device="cpu")
    rel = (np.abs(g["x"] - c["x"]) / np.abs(c["x"])).max()
    dc = np.nanmax(np.abs(np.log(g["mu_cross"]) - np.log(c["mu_cross"])))
    same = np.array_equal(np.isnan(g["mu_cross"]), np.isnan(c["mu_cross"]))
    print(f"   loops {loops}: max relative difference {rel:.2e}; max |d ln mu_cross| {dc:.2e}; same draws cross zero: {same}")
s5 = np.array([r.run(X[i], Mt[i], G.MPL, steps=800) for i in range(5)])
g5 = G.run(X[:5], Mt[:5], steps=800, device="gpu")["x"]
print(f"   against rge134.run, 5 single draws: max relative difference {(np.abs(s5 - g5) / np.abs(s5)).max():.2e}")

print("\n== 3. error in lambda(M_Pl) by step count and precision, against float64 at 6,400 steps (same 2,000 draws) ==")
ref = G.run(X, Mt, steps=6400, device="gpu")
for st in (50, 100, 200, 400, 800, 1600):
    row = []
    for prec, name in ((64, "float64"), (48, "mixed"), (32, "float32")):
        v = G.run(X, Mt, steps=st, precision=prec, device="gpu")
        row.append(f"{name} {np.abs(v['x'][:, 4] - ref['x'][:, 4]).max():.1e}")
    print(f"   steps {st:5d}: " + "; ".join(row))

print("\n== 4. speed, three loops, 200 steps ==")
n = 4_000_000
Mt = rng.uniform(168, 178, n)
X = G.start(Mt, 125.2, 0.118, 80.37)
for prec, name in ((64, "float64"), (48, "mixed"), (32, "float32")):
    G.run(X[:1000], Mt[:1000], steps=200, precision=prec)
    t = time.time(); G.run(X, Mt, steps=200, precision=prec); dt = time.time() - t
    print(f"   gpu {name:8s}: {n} draws in {dt:6.2f} s -> {n / dt:10.4g} draws per second")
m = 20000
t = time.time(); G.run(X[:m], Mt[:m], steps=200, device="cpu"); dt = time.time() - t
print(f"   numpy path  : {m} draws in {dt:6.2f} s -> {m / dt:10.4g} draws per second")
k = 20
t = time.time()
for i in range(k):
    r.run(X[i], Mt[i], G.MPL, steps=200)
dt = time.time() - t
print(f"   rge134.run  : {k} draws in {dt:6.2f} s -> {k / dt:10.4g} draws per second")
