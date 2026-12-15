"""D1 stage 4b — re-scan of the 15 stage-4 combos that did NOT pass (chi2_min > 11.83), because the stage-4 positive control failed for 2/4 combos (search-limited).
FROZEN: same objective, pass threshold and parameter space as D1_stage4_seesaw; 120 random starts x 500 NM iterations + polish for each non-passing combo (seeds differ from stage 4). Report whether any combo moves to <= 11.83 and the new minima. No criteria changed; negative-control fraction (0.7) from stage 4 is NOT recomputed (it would only increase), verdict stays 'fits, not evidence' either way.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from multiprocessing import Pool
import D1_stage4_seesaw as S
def task(i):
    b = S.fit(i, 120, 500, 9000+i, polish=True); return i, b[0], b[1].tolist()
if __name__ == "__main__":
    old = json.load(open(os.path.join(HERE, "..", "results", "D1_stage4_seesaw.json")))["results"]
    todo = [i for i, r in enumerate(old) if r["chi2_min"] > S.CHI]
    with Pool(14) as p: out = p.map(task, todo, chunksize=1)
    res = [dict(i=i, seesaw=S.combos()[i][0]["id"], charged=S.combos()[i][1]["id"], chi2_old=old[i]["chi2_min"], chi2_new=c, theta=t) for i, c, t in out]
    json.dump(dict(spec=__doc__, results=res, n_now_pass=sum(r["chi2_new"] <= S.CHI for r in res)), open(os.path.join(HERE, "..", "results", "D1_stage4b_rescan.json"), "w"), indent=1)
    for r in sorted(res, key=lambda r: r["chi2_new"]): print(f"{r['chi2_old']:9.2f} -> {r['chi2_new']:9.3f} {r['seesaw']} | {r['charged']}")
    print("n_now_pass", sum(r["chi2_new"] <= S.CHI for r in res))
