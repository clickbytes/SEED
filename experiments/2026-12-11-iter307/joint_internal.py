"""Fit two internal coordinates while keeping the common neutrino state."""
import contextlib
import io
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter303/normalized_scale.py"))
chart = prior["chart"]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


baseline = read(289, "output-charged-curve.txt")
source = read(303, "output-normalized-scale.txt")


def prepare(kin, alignment, saved):
    starts = [x for x in kin["trials"] if x["verified"] and x["alignment"]==alignment]
    matches = []
    for row in starts:
        ev, independent = chart(kin,row)
        p = ev(tuple(saved["unit"]))[2]
        diff = p-np.array(saved["physical"])
        diff[4] = np.angle(np.exp(1j*diff[4]))
        matches.append((max(abs(diff)),row,ev,independent))
    best = min(matches,key=lambda item:item[0])
    assert best[0]<1e-8
    return best[1:]


def solve(kin, saved):
    prepared = [prepare(kin,a,saved[str(a)]) for a in (102,120)]
    start = np.r_[saved["102"]["unit"],saved["120"]["unit"]]

    def evaluate(x):
        ev = [row[1](tuple(x[4*i:4*(i+1)])) for i,row in enumerate(prepared)]
        raw = np.array([ev[0][0]-ev[1][0],ev[0][2][2]-ev[1][2][2]])
        return raw, np.r_[ev[0][1],ev[1][1]]

    def constraints(w):
        raw, phys = evaluate(w[:8])
        diff = raw/.01
        return np.r_[w[8]-diff,w[8]+diff,phys-1e-8]

    starting_diff = evaluate(start)[0]
    opt = minimize(lambda x:x[8],np.r_[start,max(abs(starting_diff/.01))],method="SLSQP",
                   bounds=[(0,1)]*8+[(0,None)],constraints={"type":"ineq","fun":constraints},
                   options={"maxiter":180,"ftol":1e-12})
    reached = [row[2](opt.x[4*i:4*(i+1)]) for i,row in enumerate(prepared)]
    d = evaluate(opt.x[:8])[0]
    verified = bool(max(abs(d))<1e-8 and all(row["verified"] for row in reached))
    return {"r":kin["r"],"starting_differences_ys_heavy":starting_diff.tolist(),
            "reached_differences_ys_heavy":d.tolist(),"verified_equal":verified,
            "verified_both_original_gates":all(row["verified"] for row in reached),
            "method_success":bool(opt.success),"iterations":int(opt.nit),"method_message":str(opt.message),
            "replay": [{"alignment": row[0]["alignment"],"signs":row[0]["signs"],**point}
                       for row,point in zip(prepared,reached)]}


rows = []
for block in source["results"]:
    kin = next(row for row in baseline["rows"] if row["r"]==block["r"])
    rows.extend(solve(kin,saved) for saved in block["common_scale_attempts"] if saved["verified_equal"])
print(json.dumps({"trials":rows},indent=2))
