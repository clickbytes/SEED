"""Subset u <= 1e-9: observed 3-sigma matches at 6 leaves against chance expectation."""
import json, math
import numpy as np
rows = json.load(open("results-k6.json")); ch = {int(k): np.array(v) for k, v in json.load(open("chance-best.json")).items()}
for K in (5, 6):
    sub = [(n, v, u, er, s, c) for n, v, u, er, s, c in rows if u <= 1e-9]
    obs = [r for r in sub if (r[4] <= 3 if K == 6 else None)]
    if K == 5:
        obs = [r for r in sub if r[3].get("5", float("inf")) / r[2] <= 3]
    exp = sum(np.mean(ch[K] <= 3 * u) for _, v, u, er, s, c in sub)
    var = sum(np.mean(ch[K] <= 3 * u) * (1 - np.mean(ch[K] <= 3 * u)) for _, v, u, er, s, c in sub)
    print(f"K = {K}: targets with u <= 1e-9: {len(sub)}; within 3 sigma: {len(obs)}; chance expectation {exp:.2f} +- {math.sqrt(var):.2f}")
    for n, v, u, er, s, c in obs: print(f"     {n[:44]:<45} v = {v:.9f} u = {u:.1e}  {er[str(K)]/u:.2f} sigma, corrected p = {c:.3f}, chance prob of a match at this u = {np.mean(ch[K] <= 3*u):.3f}")
