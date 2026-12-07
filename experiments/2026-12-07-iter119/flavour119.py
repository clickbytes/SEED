"""Iteration 119, as registered in docs/iterations/iter-119.md."""
import itertools, math, random, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from seed import codata, ledger
rows = codata.parse(); L = ledger.build()
names = ["e", "mu", "tau", "u", "d", "s", "c", "b", "t"]
cod = {"e": "electron mass energy equivalent in MeV", "mu": "muon mass energy equivalent in MeV", "tau": "tau energy equivalent"}
m = {}; u = {}
for n in names:
    if n in cod: m[n] = rows[cod[n]].value; u[n] = rows[cod[n]].relative_uncertainty
    else: node = L[f"m_{n}"]; m[n] = node.value; u[n] = node.rel_uncertainty
print("masses (MeV) and relative uncertainties:", {n: (round(m[n], 4), f"{u[n]:.1e}") for n in names})
rng = np.random.default_rng(20261207)
Q = lambda a, b, c: (a + b + c) / (math.sqrt(a) + math.sqrt(b) + math.sqrt(c)) ** 2
def sigmaQ_vec(trip_m, trip_u, n=4000):
    draws = [rng.normal(mm, mm * uu, n) for mm, uu in zip(trip_m, trip_u)]
    a, b, c = (np.abs(x) for x in draws)
    q = (a + b + c) / (np.sqrt(a) + np.sqrt(b) + np.sqrt(c)) ** 2
    return q.std()
def stats(mass, unc, with_sigma=True):
    triples = list(itertools.combinations(range(9), 3)); zs = []; n2 = 0; best = (1e9, None)
    for t in triples:
        mm = [mass[i] for i in t]; uu = [unc[i] for i in t]
        q = Q(*mm); s = max(sigmaQ_vec(mm, uu, 400), 1e-12)
        z = abs(q - 2 / 3) / s; zs.append(z)
        n2 += z < 2
        if z < best[0]: best = (z, t, q, s)
    return n2, best
def pair_dev(mass, target=0.2250):
    return min(abs(math.sqrt(mass[a] / mass[b]) - target) / target for a in range(9) for b in range(9) if a != b)
mass = [m[n] for n in names]; unc = [u[n] for n in names]
n2, best = stats(mass, unc)
print(f"\nobserved: S1 (triples within 2 sigma of 2/3) = {n2}; S2 best z = {best[0]:.2f} for {[names[i] for i in best[1]]} (Q = {best[2]:.6f} +- {best[3]:.1e})")
trip_table = []
for t in itertools.combinations(range(9), 3):
    mm = [mass[i] for i in t]; uu = [unc[i] for i in t]; q = Q(*mm); s = max(sigmaQ_vec(mm, uu, 400), 1e-12)
    trip_table.append((abs(q - 2 / 3) / s, [names[i] for i in t], q, s))
trip_table.sort()
print("   closest 6 triples (z, triple, Q, sigma_Q):", [(round(z, 2), tr, round(q, 4), f"{s:.1e}") for z, tr, q, s in trip_table[:6]])
cab = pair_dev(mass); ds = abs(math.sqrt(m['d'] / m['s']) - 0.2250) / 0.2250
print(f"S3 Cabibbo: smallest pair deviation {cab:.4f}; for (d, s): sqrt(m_d/m_s) = {math.sqrt(m['d']/m['s']):.4f} -> deviation {ds:.4f}")
# null
lo, hi = math.log(min(mass)), math.log(max(mass)); N = 2000
rngp = random.Random(7); S1 = []; S2 = []; S3 = []
for _ in range(N):
    ms = [math.exp(rngp.uniform(lo, hi)) for _ in range(9)]; order = list(range(9)); rngp.shuffle(order)
    mass_n = [ms[i] for i in order]
    a, b = stats(mass_n, unc)
    S1.append(a); S2.append(b[0]); S3.append(pair_dev(mass_n))
def pct(v, p): v = sorted(v); return v[int(p * (len(v) - 1))]
print(f"\nnull ({N} sets): S1 mean {np.mean(S1):.2f}, 97.5th pct {pct(S1, .975)}; best z median {np.median(S2):.2f}, 2.5th pct {pct(S2, .025):.2f}; Cabibbo pair deviation median {np.median(S3):.4f}, 2.5th pct {pct(S3, .025):.4f}")
print(f"GATE E1 (S1 above the 97.5th percentile): observed {n2} vs {pct(S1, .975)} -> {'met' if n2 > pct(S1, .975) else 'not met'}; share of null with S1 >= observed: {np.mean([x >= n2 for x in S1]):.3f}")
print(f"GATE E2 (best z below the 2.5th percentile): observed {best[0]:.2f} vs {pct(S2, .025):.2f} -> {'met' if best[0] < pct(S2, .025) else 'not met'}; share of null with best z <= observed: {np.mean([x <= best[0] for x in S2]):.4f}")
print(f"GATE E3 (Cabibbo (d,s) deviation below the 2.5th percentile of the smallest pair deviation): observed {ds:.4f} vs {pct(S3, .025):.4f} -> {'met' if ds < pct(S3, .025) else 'not met'}")
