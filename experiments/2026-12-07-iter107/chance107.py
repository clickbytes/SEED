"""G2 chance expectation and G3 power: random targets, same value range as the real ones."""
import json, math, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gpumeter
rng = np.random.default_rng(20261207)
N = 200
vals = np.exp(rng.uniform(math.log(1.2), math.log(5000), N))
res = {}
for K in (4, 5, 6):
    E, t, log = gpumeter.run_gpu(vals.tolist(), [], K, tag=f"chance{K}")
    best = np.min(E[:, :, 0], axis=1)                     # best error over all levels <= K
    res[K] = best
    print(f"K = {K}: {t:.0f} s; median best error over random targets {np.median(best):.1e}")
us = [1e-6, 1e-8, 1e-10, 1e-11]
print("\nfraction of random targets with a formula of <= K leaves within 3 sigma by chance (G3):")
print(f"{'u':>8}" + "".join(f"{'K='+str(K):>10}" for K in res))
for u in us:
    print(f"{u:>8.0e}" + "".join(f"{np.mean(res[K] <= 3 * u):>10.2f}" for K in res))
# expectation for the 50 real targets
rows = json.load(open("results-k6.json"))
for K in (4, 5, 6):
    exp = sum(np.mean(res[K] <= 3 * u) for _, v, u, er, s, c in rows)
    real = None
    print(f"K = {K}: chance expectation of 3-sigma matches among the 50 real targets = {exp:.1f}")
json.dump({str(K): res[K].tolist() for K in res}, open("chance-best.json", "w"))
