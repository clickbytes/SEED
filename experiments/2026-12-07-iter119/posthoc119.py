"""Post hoc statistic added after seeing that the registered best-z statistic is poorly designed (iteration 119)."""
import itertools, math, random, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from seed import codata, ledger
rows = codata.parse(); L = ledger.build()
names = ["e", "mu", "tau", "u", "d", "s", "c", "b", "t"]
cod = {"e": "electron mass energy equivalent in MeV", "mu": "muon mass energy equivalent in MeV", "tau": "tau energy equivalent"}
mass = [rows[cod[n]].value if n in cod else L[f"m_{n}"].value for n in names]
Q = lambda a, b, c: (a + b + c) / (math.sqrt(a) + math.sqrt(b) + math.sqrt(c)) ** 2
def devs(ms): return sorted((abs(Q(*(ms[i] for i in t)) - 2 / 3), t) for t in itertools.combinations(range(9), 3))
obs = devs(mass)
print("closest triples to 2/3 by absolute deviation:", [(f"{d:.1e}", [names[i] for i in t]) for d, t in obs[:5]])
lo, hi = math.log(min(mass)), math.log(max(mass)); rng = random.Random(11); N = 20000
best = []
for _ in range(N):
    ms = [math.exp(rng.uniform(lo, hi)) for _ in range(9)]
    best.append(devs(ms)[0][0])
for label, thr in (("lepton triple", obs[0][0]), ("second-closest observed triple", obs[1][0]), ("closest quark-only triple", min(d for d, t in obs if all(i >= 3 for i in t)))):
    print(f"  null share with some triple at least as close as the {label} ({thr:.1e}): {sum(b <= thr for b in best)/N:.4f}")

# Cabibbo pair: share of null sets whose closest pair is at least as close as the observed (d, s) deviation (post hoc, same null)
def pair_dev(ms, target=0.2250): return min(abs(math.sqrt(ms[a] / ms[b]) - target) / target for a in range(9) for b in range(9) if a != b)
obs_c = pair_dev(mass); rng = random.Random(13); cnt = 0
for _ in range(N):
    ms = [math.exp(rng.uniform(lo, hi)) for _ in range(9)]; cnt += pair_dev(ms) <= obs_c
print(f"Cabibbo: closest pair among 72 deviates by {obs_c:.4f}; null share with a pair at least as close: {cnt/N:.3f}")
