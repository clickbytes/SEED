"""Numerical tangent study and independent replay in the paired inverse chart."""
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(ROOT / "2026-12-11-iter286/invert_charged.py"))
C, INV, audit = B["C"], B["INV"], B["audit"]
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
op = [3.,4.5,1/6]
widths = np.array([.01,.01,3*SHARED["CKM_WIDTH"][0],2*JOINT["ERROR_LOW"][2],2*JOINT["ERROR_LOW"][0]])
blocks = json.loads((ROOT / "2026-12-11-iter329/output-released-internal.txt")
                    .read_text(encoding="utf-8-sig"))
kinematics = json.loads((ROOT / "2026-12-11-iter325/output-extended.txt")
                       .read_text(encoding="utf-8-sig"))


def chart(block, row):
    a = int(row["alignment"]==120)
    signs, orientation = row["signs"], row["orientation"]
    left = INV["up_rotation"](signs)
    p0 = np.array(row["physical"])
    E = SHARED["blocks"](p0[None,:],op)[2][0]
    f = np.linalg.svd(E)[0][:,1]
    P = np.outer(f,f.conj())
    target = block["target"]

    def evaluate(unit, validate=False):
        p = B["recover"](unit[None,:],op,P,p0[6],target["r"])[0]
        score = SHARED["evaluate"](p[None,:],a,left,op)[0]
        D = SHARED["blocks"](p[None,:],op)[1][0]
        ys = np.linalg.svd(D,compute_uv=False)[0]
        output = np.r_[ys,p[2],score[[7,15,13]]]
        if not validate:
            return output
        physical_unit = (np.array([score[7],score[15],score[8],p[0],score[9],p[5],p[6]])-C["LOW"])/(C["HIGH"]-C["LOW"])
        group = {"alignment":str(row["alignment"]),"signs":signs,"mirror":1,"root":1,"operator":op}
        _,_,reconstructed,_,valid = C["evaluate"](physical_unit[None,:],left,group,1,1,compute_holdout=False)
        err = reconstructed[0]-p
        err[4] = np.angle(np.exp(1j*err[4]))
        ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
        obs = audit["observe"](p[None,:],left,a,op)
        residuals = np.r_[obs["delta_from_j_and_moduli_deg"]-target["delta_deg"],obs["mee_meV"]-3,
                          np.array(ind["mixing_angles"])-[target["solar_sin2"],block["atmospheric_sin2"],
                                                       block["reactor_sin2"]]]
        direct = np.r_[ys,p[2],ind["ckm_modulus_us"],ind["held_out_quark"][2],ind["held_out_quark"][0]]
        np.testing.assert_allclose(output,direct,atol=1e-10,rtol=0)
        good = bool(valid[0] and max(abs(err))<1e-8 and obs["jpmns_orientation"]==orientation and
                    p[2]<=2 and ind["independent_gate"]<=1 and abs(residuals[0])<1e-7 and
                    max(abs(residuals[1:]))<1e-8)
        return direct,{"gate":ind["independent_gate"],"heavy":float(p[2]),"verified":good,
                       "replay_error":float(max(abs(err))),"target_error":residuals.tolist()}

    return evaluate


def profile(block):
    original = next(row for row in kinematics if row.get("target", {}).get("delta_deg")==block["phase_deg"])
    block = {**block,"atmospheric_sin2":original["atmospheric_sin2"]}
    seed = max((x for x in block["trials"] if x["verified_equal"]),key=lambda x:x["minimum_margin"])
    points = seed["replay"]
    f = [chart(block,row) for row in points]
    x0 = np.r_[points[0]["unit"],points[1]["unit"]]

    def diff(x):
        return (f[0](x[:4])-f[1](x[4:]))/widths

    base = diff(x0)
    estimates = []
    previous = None
    for h in (1e-4,1e-5,1e-6):
        cols, inward = [], []
        for i,d in enumerate(np.eye(8)*h):
            if x0[i]+h>1:
                cols.append((3*base-4*diff(x0-d)+diff(x0-2*d))/(2*h))
                inward.append(i)
            elif x0[i]-h<0:
                cols.append((-3*base+4*diff(x0+d)-diff(x0+2*d))/(2*h))
                inward.append(i)
            else:
                cols.append((diff(x0+d)-diff(x0-d))/(2*h))
        J = np.column_stack(cols)
        U,S,V = np.linalg.svd(J,full_matrices=True)
        estimates.append({"h":h,"jacobian":J.tolist(),"singular_values":S.tolist(),"inward_indices":inward,
                          "difference_from_previous":float(np.max(np.abs(J-previous))) if previous is not None else None})
        previous = J
    # Test the weakest nonzero singular direction and one exact numerical
    # kernel vector. The latter is not necessarily unique because n > m.
    direction = {"weakest_resolved": V[4], "kernel": V[5]}
    response = []
    for label,v in direction.items():
        for step in (-2e-5,-1e-5,1e-5,2e-5):
            x = x0+step*v
            if np.any(x<0) or np.any(x>1):
                response.append({"direction":label,"step":step,"both_verified":False,"reason":"outside_chart"})
                continue
            a,ap = f[0](x[:4],True)
            b,bp = f[1](x[4:],True)
            d = (a-b)/widths-base
            pred = step*J@v
            response.append({"direction":label,"step":step,"both_verified":bool(ap["verified"] and bp["verified"]),
                             "replay":[ap,bp],"delta_normalized":d.tolist(),"linear_delta":pred.tolist(),
                             "error_max":float(max(abs(d-pred))),"weak_combination_delta":float(U[:,-1]@d)})
    return {"phase":block["phase_deg"],"signs":[p["signs"] for p in points],
            "base_difference_normalized":base.tolist(),"estimates":estimates,
            "weakest_left_coefficients":U[:,-1].tolist(),"weakest_right_direction":V[4].tolist(),
            "kernel_right_direction":V[5].tolist(),"response":response}


print(json.dumps({"quantity_order":["ys","heavy","Vus","VtdVts","alpha_deg"],
                  "normalizations":widths.tolist(),"phases":[profile(block) for block in blocks]},indent=2))
