"""Verify simultaneous internal matches on four fixed-normalization charts."""
from functools import lru_cache
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(ROOT / "2026-12-11-iter286/invert_charged.py"))
C, INV, audit = B["C"], B["INV"], B["audit"]
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
rows = json.loads((ROOT / "2026-12-11-iter313/output-fixed-mass.txt")
                  .read_text(encoding="utf-8-sig"))


def chart(block, start):
    a = int(start["alignment"]==120)
    op, signs, orientation = (start[k] for k in ("operator","signs","orientation"))
    left = INV["up_rotation"](signs)
    point = np.array(start["physical"])
    charged = SHARED["blocks"](point[None,:],op)[2][0]
    f = np.linalg.svd(charged)[0][:,1]
    P = np.outer(f,f.conj())
    target = block["target"]
    assert target["atmospheric_eV2"]==.002514

    @lru_cache(maxsize=32)
    def evaluate(key):
        p = B["recover"](np.array([key]),op,P,point[6],target["r"])[0]
        score = SHARED["evaluate"](p[None,:],a,left,op)[0]
        _, down, _, _ = SHARED["blocks"](p[None,:],op)
        U,s,_ = np.linalg.svd(down[0])
        D = np.eye(3,dtype=complex)
        D[:2,:2] = U[:,::-1]
        V = left.conj().T@D
        orient = (V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag*orientation
        held = score[13:16]-JOINT["OBSERVED"]
        observed = np.r_[score[[7,15,8]],p[0],score[9],p[5],p[6]]
        unit = (observed-C["LOW"])/(C["HIGH"]-C["LOW"])
        margins = np.r_[1-score[1:7],1+score[1:7],1-held/(2*JOINT["ERROR_HIGH"]),
                        1+held/(2*JOINT["ERROR_LOW"]),1-p[2]/2]
        limits = np.r_[unit[:5],1-unit[:5],orient/.00003]
        return np.array([s[0],p[2]]), margins, limits, p, unit

    def replay(x):
        internal,margins,limits,p,unit = evaluate(tuple(x))
        group = {"alignment":str(start["alignment"]),"signs":signs,"mirror":1,"root":1,"operator":op}
        _,_,reconstructed,_,valid = C["evaluate"](unit[None,:],left,group,1,1,compute_holdout=False)
        error = reconstructed[0]-p
        error[4] = np.angle(np.exp(1j*error[4]))
        ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
        obs = audit["observe"](p[None,:],left,a,op)
        residuals = np.r_[obs["delta_from_j_and_moduli_deg"]-target["delta_deg"],obs["mee_meV"]-3,
                          np.array(ind["mixing_angles"])-[target["solar_sin2"],block["atmospheric_sin2"],block["reactor_sin2"]]]
        verified = bool(valid[0] and max(abs(error))<1e-8 and min(limits)>=-1e-10 and
                        obs["jpmns_orientation"]==orientation and ind["independent_gate"]<=1 and p[2]<=2 and
                        abs(residuals[0])<1e-7 and max(abs(residuals[1:]))<1e-8)
        return {"alignment":start["alignment"],"signs":signs,"orientation":orientation,
                "normalized_ys":float(internal[0]),"heavy_ratio":float(internal[1]),
                "gate":ind["independent_gate"],"minimum_margin":float(min(margins)),
                "verified":verified,"inverse_error_max":float(max(abs(error))),
                "target_errors":residuals.tolist(),"physical":p.tolist(),"unit":x.tolist()}

    return evaluate,replay


def solve(block, first, second):
    prepared = [chart(block,start) for start in (first,second)]
    start = np.r_[first["unit"],second["unit"]]

    def evaluate(x):
        ev = [f[0](tuple(x[i*4:(i+1)*4])) for i,f in enumerate(prepared)]
        return ev[0][0]-ev[1][0],np.r_[ev[0][1],ev[1][1]],np.r_[ev[0][2],ev[1][2]]

    def inequalities(x):
        _, margins, limits = evaluate(x[:8])
        return np.r_[margins-x[8],limits]

    d0, margin0, limits0 = evaluate(start)
    opt = minimize(lambda x:-x[8],np.r_[start,max(0.,min(margin0))],method="SLSQP",
                   bounds=[(0,1)]*9,constraints=[{"type":"ineq","fun":inequalities},
                                                 {"type":"eq","fun":lambda x:evaluate(x[:8])[0]/.01}],
                   options={"maxiter":180,"ftol":1e-12})
    reached = [f[1](opt.x[i*4:(i+1)*4]) for i,f in enumerate(prepared)]
    d, margin, limits = evaluate(opt.x[:8])
    return {"start_signs":[first["signs"],second["signs"]],"starting_differences":d0.tolist(),
            "starting_margin":float(min(margin0)),"starting_chart_margin":float(min(limits0)),
            "equality_differences":d.tolist(),"minimum_margin":float(min(margin)),
            "chart_margin":float(min(limits)),"solver_success":bool(opt.success),
            "solver_message":str(opt.message),"iterations":int(opt.nit),"replay":reached,
            "verified_equal":bool(max(abs(d))<1e-8 and all(x["verified"] for x in reached))}


output = []
for block in rows:
    first = [x for x in block["trials"] if x["verified"] and x["alignment"]==102]
    second = sorted((x for x in block["trials"] if x["verified"] and x["alignment"]==120),
                    key=lambda x:x["loss"])[:2]
    trials = [solve(block,min((x for x in first if x["signs"]==p["signs"]),default=min(first,key=lambda x:x["loss"]),
                              key=lambda x:x["loss"]),p) for p in second]
    output.append({"reactor_sin2":block["reactor_sin2"],"target":block["target"],"trials":trials})
print(json.dumps(output,indent=2))
