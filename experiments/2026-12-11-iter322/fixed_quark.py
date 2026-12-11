"""Fit three existing quark quantities while retaining both internal matches."""
import contextlib
from functools import lru_cache
import io
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter318/fixed_normalization_internal.py"))
SHARED, JOINT, INV = (prior[k] for k in ("SHARED","JOINT","INV"))
chart = prior["chart"]
width = np.array([3*SHARED["CKM_WIDTH"][0],2*JOINT["ERROR_LOW"][2],2*JOINT["ERROR_LOW"][0]])


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


def locate(block, saved):
    matching = [x for x in block["trials"] if x["verified"] and
                x["alignment"]==saved["alignment"] and x["signs"]==saved["signs"]]
    matches = []
    for row in matching:
        ev, independent = chart(block,row)
        p = ev(tuple(saved["unit"]))[3]
        diff = p-np.array(saved["physical"])
        diff[4] = np.angle(np.exp(1j*diff[4]))
        matches.append((max(abs(diff)),ev,independent))
    best = min(matches,key=lambda item:item[0])
    assert best[0]<1e-8
    return best[1:]


def fit(block, trial):
    seeds = trial["replay"]
    prepared = [locate(block,saved) for saved in seeds]
    up = [INV["up_rotation"](saved["signs"]) for saved in seeds]
    a = [int(saved["alignment"]==120) for saved in seeds]
    progs = [min((x for x in block["trials"] if x["verified"] and x["alignment"]==saved["alignment"]
                  and x["signs"]==saved["signs"]),key=lambda x:x["loss"])["operator"] for saved in seeds]
    start = np.r_[seeds[0]["unit"],seeds[1]["unit"]]

    @lru_cache(maxsize=32)
    def evaluate(key):
        ev = [f[0](key[i*4:(i+1)*4]) for i,f in enumerate(prepared)]
        q = [SHARED["evaluate"](row[3][None,:],a[i],up[i],progs[i])[0,[7,15,13]]
             for i,row in enumerate(ev)]
        return q[0]-q[1],ev[0][0]-ev[1][0],np.r_[ev[0][1],ev[1][1],ev[0][2],ev[1][2]]

    d0, inv0, margin0 = evaluate(tuple(start))

    def constraints(w):
        diff, _, limits = evaluate(tuple(w[:8]))
        return np.r_[w[8]-diff/width,w[8]+diff/width,limits-1e-8]

    fit = minimize(lambda x:x[8],np.r_[start,max(abs(d0/width))],method="SLSQP",
                   bounds=[(0,1)]*8+[(0,None)],constraints=[{"type":"ineq","fun":constraints},
                      {"type":"eq","fun":lambda x:evaluate(tuple(x[:8]))[1]/.01}],
                   options={"maxiter":180,"ftol":1e-12})
    reached = [f[1](fit.x[i*4:(i+1)*4]) for i,f in enumerate(prepared)]
    d, inv, limits = evaluate(tuple(fit.x[:8]))
    verified = bool(max(abs(inv))<1e-8 and all(x["verified"] for x in reached))
    return {"signs":[x["signs"] for x in seeds],"verified_pair":verified,
            "exact_primary_quark_equality":bool(verified and max(abs(d/width))<1e-8),
            "starting_primary_differences":d0.tolist(),"starting_normalized_mismatch":float(max(abs(d0/width))),
            "reached_primary_differences":d.tolist(),"reached_normalized_mismatch":float(max(abs(d/width))),
            "opening_internal_differences":inv0.tolist(),"final_internal_differences":inv.tolist(),
            "starting_minimum_margin":float(min(margin0)),"final_minimum_margin":float(min(limits)),
            "solver_success":bool(fit.success),"solver_message":str(fit.message),
            "replay":reached}


block = next(r for r in read(313,"output-fixed-mass.txt") if r["reactor_sin2"]==.02157)
source = next(r for r in read(318,"output-fixed-internal.txt") if r["reactor_sin2"]==.02157)
print(json.dumps({"target":block["target"],"reactor_sin2":block["reactor_sin2"],"normalizations":width.tolist(),
                  "trials":[fit(block,trial) for trial in source["trials"] if trial["verified_equal"]]},indent=2))
