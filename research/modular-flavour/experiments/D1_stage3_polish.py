"""D1 stage 3 polish (review item 7): start from the best theta of BOTH stage-3 runs (high-scale ratios run and pole-ratio run) for each of the 24 models and polish with Nelder-Mead (2000 iterations, restarted 3x with perturbation).
FROZEN: same objective (D1_stage3_gcp.evaluate with the pole-ratio constants as in D1), pass chi2<=9 unchanged; report converged per-model chi2 and whether the pass set changes. No new criteria.
"""
import sys, os, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
import D1_stage3_gcp as S
A = json.load(open(os.path.join(HERE, "..", "results", "D1_stage3_gcp.json"))); B = json.load(open(os.path.join(HERE, "..", "results", "D1_stage3_gcp_pole.json")))
def task(i):
    m = S.models()[i]; ra = [r for r in A["results"] if r["id"] == m["id"]][0]; rb = [r for r in B["results"] if r["id"] == m["id"]][0]
    best = (1e9, None)
    for r in (ra, rb):
        th0 = np.array(r["theta"]); ax = r["axis"]
        cur = th0.copy(); rng = np.random.default_rng(i)
        for rep in range(3):
            o = minimize(lambda t: S.evaluate(m, t, ax)[0], cur, method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-9, fatol=1e-10))
            if o.fun < best[0]: best = (float(o.fun), o.x.tolist(), ax)
            cur = o.x*(1+rng.normal(0, 0.02, 4))
    return dict(id=m["id"], chi2_before=[ra["chi2_min"], rb["chi2_min"]], chi2_polished=best[0], theta=best[1], axis=best[2], best=S.evaluate(m, np.array(best[1]), best[2])[1])
if __name__ == "__main__":
    n = len(S.models())
    with Pool(14) as p: out = p.map(task, range(n), chunksize=1)
    passes = [r["id"] for r in out if r["chi2_polished"] <= S.CHI]
    json.dump(dict(spec=__doc__, results=out, n_pass=len(passes)), open(os.path.join(HERE, "..", "results", "D1_stage3_polish.json"), "w"), indent=1, default=float)
    for r in sorted(out, key=lambda r: r["chi2_polished"]): print(f"{r['chi2_polished']:9.4f} (was {min(r['chi2_before']):8.3f}) {r['id']}")
    print("n_pass", len(passes))
