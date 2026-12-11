"""Maximize simultaneous gate slack while keeping both internal equalities."""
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


base = read(289, "output-charged-curve.txt")
matched = read(307, "output-joint-internal.txt")


def locate(kin, alignment, saved):
    rows = [r for r in kin["trials"] if r["verified"] and r["alignment"]==alignment
            and r["signs"]==saved["signs"]]
    matches = []
    for row in rows:
        ev, independent = chart(kin,row)
        p = ev(tuple(saved["unit"]))[2]
        diff = p-np.array(saved["physical"])
        diff[4] = np.angle(np.exp(1j*diff[4]))
        matches.append((max(abs(diff)),ev,independent))
    best = min(matches,key=lambda item:item[0])
    assert best[0]<1e-8
    return best[1:]


def solve(kin, seeds, name):
    prepared = [locate(kin,a,seed) for a,seed in zip((102,120),seeds)]
    start = np.r_[seeds[0]["unit"],seeds[1]["unit"]]

    def evaluate(x):
        ev = [row[0](tuple(x[i*4:(i+1)*4])) for i,row in enumerate(prepared)]
        raw = np.array([ev[0][0]-ev[1][0],ev[0][2][2]-ev[1][2][2]])
        return raw, np.r_[ev[0][1][:19],ev[1][1][:19]],np.r_[ev[0][1][19:],ev[1][1][19:]]

    def inequalities(x):
        _, margins, chart_limits = evaluate(x[:8])
        return np.r_[margins-x[8],chart_limits]

    d0, margin0, geometry0 = evaluate(start)
    opt = minimize(lambda x:-x[8],np.r_[start,max(0.,min(margin0))],method="SLSQP",
                   bounds=[(0,1)]*9,constraints=[{"type":"ineq","fun":inequalities},
                                                 {"type":"eq","fun":lambda x:evaluate(x[:8])[0]/.01}],
                   options={"maxiter":180,"ftol":1e-12})
    reached = [row[1](opt.x[i*4:(i+1)*4]) for i,row in enumerate(prepared)]
    d, margin, geometry = evaluate(opt.x[:8])
    verified = bool(max(abs(d))<1e-8 and all(row["verified"] for row in reached))
    return {"r":kin["r"],"source":name,"signs":[seed["signs"] for seed in seeds],
            "starting_differences":d0.tolist(),"starting_margin":float(min(margin0)),
            "starting_chart_margin":float(min(geometry0)),"verified_equal":verified,
            "reached_differences":d.tolist(),"reached_margin":float(min(margin)),
            "reached_chart_margin":float(min(geometry)),"solver_success":bool(opt.success),
            "solver_message":str(opt.message),"iterations":int(opt.nit),"replay":reached}


results = []
for p in matched["trials"]:
    assert p["verified_equal"]
    kin = next(row for row in base["rows"] if row["r"]==p["r"])
    results.append(solve(kin,p["replay"],"307-dual"))
for r in (.0297,.0299,.0302):
    kin = next(row for row in base["rows"] if row["r"]==r)
    seeds = [min((p for p in kin["trials"] if p["verified"] and p["alignment"]==a and
                  p["signs"]==[1,-1]),key=lambda p:p["loss"]) for a in (102,120)]
    results.append(solve(kin,seeds,"289-original"))
verified = [r for r in results if r["verified_equal"]]
print(json.dumps({"best":max(verified,key=lambda r:r["reached_margin"]) if verified else None,
                  "trials":results},indent=2))
