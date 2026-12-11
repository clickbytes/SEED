"""Reconstruct a positive common slack around the reflected finite-width target."""
from functools import lru_cache
import json
from pathlib import Path
import runpy
import sys

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
C = runpy.run_path(str(ROOT / "2026-12-11-iter206/condition_q.py"))
audit = runpy.run_path(str(ROOT / "2026-12-11-iter204/independent_audit.py"))
INV = C["INVERSE"]
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
low, high = SHARED["LOW"][:5], SHARED["HIGH"][:5]
saved = json.loads((ROOT / "2026-12-11-iter284/output-smooth-gate.txt").read_text(encoding="utf-8-sig"))
starts = [x for x in saved["trials"] if x["target_width_hit"]]
target = np.array([255.76433268967656, 3., .31532485169015323, .447, .02270457184752106])
widths = np.array([.1, .001, .0001, .0001, .00001])
names = ["dirac_phase","mass","solar","atmospheric","reactor","joint_gate","heavy_ratio","splitting_ratio"]
component_names = ["Vus","down_ratio","double_ratio","solar_gate","atmospheric_gate","reactor_gate",
                   "unitarity_alpha","unitarity_gamma","unitarity_ratio"]
MOVE = "--move" in sys.argv


def refine(start):
    p0 = np.array(start["physical"])
    op, signs = start["operator"], start["signs"]
    group = {"alignment":"120","signs":signs,"mirror":1,"root":1,"operator":op}
    left = INV["up_rotation"](signs)
    orient0 = audit["observe"](p0[None,:],left,1,op)["jpmns_orientation"]
    @lru_cache(maxsize=32)
    def evaluate(key):
        x = np.array(key)
        tail = p0[5:]+(2*x[5:]-1)*np.array([.00002,.005]) if MOVE else p0[5:]
        p = np.r_[low+(high-low)*x[:5],tail]
        rnu_slack = 1-abs((p[5]-.0299)/.0009)
        score = SHARED["evaluate"](p[None,:],1,left,op)[0]
        obs = audit["observe"](p[None,:],left,1,op)
        angle_mass = np.r_[obs["delta_from_j_and_moduli_deg"],obs["mee_meV"],score[10:13]]
        d = (angle_mass-target)/widths
        quarks = score[1:7]
        held_offset = score[13:16]-JOINT["OBSERVED"]
        slack = np.r_[1-d,1+d,1-quarks,1+quarks,
                      1-held_offset/(2*JOINT["ERROR_HIGH"]),1+held_offset/(2*JOINT["ERROR_LOW"]),
                      1-p[2]/2,rnu_slack]
        forward = np.array([score[7],score[15],score[8],p[0],score[9],p[5],p[6]])
        unit = (forward-C["LOW"])/(C["HIGH"]-C["LOW"])
        physical_limits = np.r_[unit[:5],1-unit[:5],orient0*obs["jq_quartet_12"]/.00003]
        gate_pieces = np.r_[1-np.abs(quarks),
                            np.minimum(1-held_offset/(2*JOINT["ERROR_HIGH"]),
                                       1+held_offset/(2*JOINT["ERROR_LOW"]))]
        return slack, physical_limits, p, unit, gate_pieces

    def constraints(v):
        slack, limits, _, _, _ = evaluate(tuple(v[:-1]))
        return np.r_[slack-v[-1], limits]

    initial = (p0[:5]-low)/(high-low)
    x0 = np.r_[initial,.5,.5,0.] if MOVE else np.r_[initial,0.]
    result = minimize(lambda v:-v[-1],x0,method="SLSQP",
                      bounds=[(0,1)]*len(x0),constraints={"type":"ineq","fun":constraints},
                      options={"maxiter":200,"ftol":1e-12})
    _, limits, p, unit, gate_pieces = evaluate(tuple(result.x[:-1]))
    _, _, reconstructed, _, valid = C["evaluate"](unit[None,:],left,group,1,1,compute_holdout=False)
    diff = reconstructed[0]-p
    diff[4] = np.angle(np.exp(1j*diff[4]))
    ind = audit["forward_gate_and_determinant"](p,left,1,op,signs)
    obs = audit["observe"](p[None,:],left,1,op)
    angles = np.r_[obs["delta_from_j_and_moduli_deg"],obs["mee_meV"],ind["mixing_angles"]]
    d = (angles-target)/widths
    margins = np.r_[1-abs(d),1-ind["independent_gate"],1-p[2]/2,1-abs((p[5]-.0299)/.0009)]
    joint = float(min(margins))
    verified = bool(valid[0] and max(abs(diff)) < 1e-8 and min(limits) >= -1e-10
                    and joint >= .0001 and obs["jpmns_orientation"]==orient0)
    return {"signs":signs,"optimizer_success":bool(result.success),"iterations":int(result.nit),
            "optimizer_message":str(result.message),"verified":verified,"common_slack":joint,
            "fractional_slacks":dict(zip(names,margins.tolist())),
            "tight_groups":[name for name,value in zip(names,margins) if value <= joint+1e-5],
            "subcomponent_slacks":dict(zip(component_names,gate_pieces.tolist())),
            "joint_gate":ind["independent_gate"],"inverse_replay_max":float(max(abs(diff))),
            "physical":p.tolist(),"observables":angles.tolist()}


rows = [refine(start) for start in starts]
verified = [r for r in rows if r["verified"]]
print(json.dumps({"best":max(verified,key=lambda r:r["common_slack"]) if verified else None,
                  "trials": rows}, indent=2))
