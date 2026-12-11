"""Bounded continuation of the contrast epigraph from both 329 pairs."""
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
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter333/pair_tangent.py"))
B, C, INV, audit = (prior[k] for k in ("B","C","INV","audit"))
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
scales, op = prior["widths"], prior["op"]
blocks, kinematics = prior["blocks"], prior["kinematics"]


def chart(block, row):
    a = int(row["alignment"]==120)
    signs, orientation = row["signs"], row["orientation"]
    left = INV["up_rotation"](signs)
    p0 = np.array(row["physical"])
    E = SHARED["blocks"](p0[None,:],op)[2][0]
    f = np.linalg.svd(E)[0][:,1]
    P = np.outer(f,f.conj())
    target = block["target"]

    @lru_cache(maxsize=32)
    def evaluate(key):
        x = np.array(key)
        p = B["recover"](x[None,:],op,P,p0[6],target["r"])[0]
        score = SHARED["evaluate"](p[None,:],a,left,op)[0]
        _,D,_,_ = SHARED["blocks"](p[None,:],op)
        U,s,_ = np.linalg.svd(D[0])
        ud = np.eye(3,dtype=complex)
        ud[:2,:2] = U[:,::-1]
        V = left.conj().T@ud
        J = (V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag
        held = score[13:16]-JOINT["OBSERVED"]
        observable = np.array([score[7],score[15],score[8],p[0],score[9],p[5],p[6]])
        chart_unit = (observable-C["LOW"])/(C["HIGH"]-C["LOW"])
        physical_limits = np.r_[1-score[1:7],1+score[1:7],1-held/(2*JOINT["ERROR_HIGH"]),
                                1+held/(2*JOINT["ERROR_LOW"]),1-p[2]/2,
                                chart_unit[:5],1-chart_unit[:5],orientation*J/.00003]
        return np.r_[s[0],p[2],score[[7,15,13]]],physical_limits,p,chart_unit

    def replay(x):
        predicted,limits,p,chart_unit = evaluate(tuple(x))
        group = {"alignment":str(row["alignment"]),"signs":signs,"mirror":1,"root":1,"operator":op}
        _,_,restored,_,valid = C["evaluate"](chart_unit[None,:],left,group,1,1,compute_holdout=False)
        error = restored[0]-p
        error[4] = np.angle(np.exp(1j*error[4]))
        ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
        obs = audit["observe"](p[None,:],left,a,op)
        direct = np.r_[predicted[0],p[2],ind["ckm_modulus_us"],ind["held_out_quark"][2],ind["held_out_quark"][0]]
        np.testing.assert_allclose(direct,predicted,atol=1e-10,rtol=0)
        residuals = np.r_[obs["delta_from_j_and_moduli_deg"]-target["delta_deg"],obs["mee_meV"]-3,
                          np.array(ind["mixing_angles"])-[target["solar_sin2"],block["atmospheric_sin2"],
                                                       block["reactor_sin2"]]]
        verified = bool(valid[0] and max(abs(error))<1e-8 and min(limits)>=-1e-10 and
                        obs["jpmns_orientation"]==orientation and ind["independent_gate"]<=1 and p[2]<=2 and
                        abs(residuals[0])<1e-7 and max(abs(residuals[1:]))<1e-8)
        return {"quantities":direct.tolist(),"gate":ind["independent_gate"],
                "minimum_feasibility_margin":float(min(limits)),"verified":verified,
                "chart_replay_error":float(max(abs(error))),"shared_neutrino_error":residuals.tolist(),
                "physical":p.tolist(),"unit":x.tolist()}

    return evaluate,replay


def study(block):
    orig = next(row for row in kinematics if row.get("target", {}).get("delta_deg")==block["phase_deg"])
    block = {**block,"atmospheric_sin2":orig["atmospheric_sin2"]}
    seed = max((x for x in block["trials"] if x["verified_equal"]),key=lambda x:x["minimum_margin"])
    fs = [chart(block,row) for row in seed["replay"]]
    x0 = np.r_[seed["replay"][0]["unit"],seed["replay"][1]["unit"]]

    @lru_cache(maxsize=32)
    def evaluate(key):
        parts = [f[0](key[4*i:4*(i+1)]) for i,f in enumerate(fs)]
        return (parts[0][0]-parts[1][0])/scales,np.r_[parts[0][1],parts[1][1]]

    def replay(x):
        a,b = fs[0][1](x[:4]),fs[1][1](x[4:])
        d = (np.array(a["quantities"])-b["quantities"])/scales
        return {"verified":bool(a["verified"] and b["verified"]),"max_normalized":float(max(abs(d))),
                "normalized_contrasts":d.tolist(),"raw_contrasts":(d*scales).tolist(),"replay":[a,b]}

    original = replay(x0)
    assert original["verified"]
    J = np.array(prior["profile"](block)["estimates"][-1]["jacobian"])
    residual = np.array(original["normalized_contrasts"])
    direction = np.linalg.lstsq(J,-residual,rcond=1e-8)[0]
    newton = {"step_linf":float(max(abs(direction))),
              "predicted_max_residual":float(max(abs(J@direction+residual))),
              "direction":direction.tolist()}
    records, current, best = [], x0, original
    for radius in (.002,.008,.025,.05,.1):
        lower = np.maximum(0,x0-radius)
        upper = np.minimum(1,x0+radius)

        def limits(w):
            d, margin = evaluate(tuple(w[:8]))
            return np.r_[w[8]-d,w[8]+d,margin-1e-8]

        opt = minimize(lambda v:v[8],np.r_[current,best["max_normalized"]],method="SLSQP",
                       bounds=list(zip(lower,upper))+[(0,None)],constraints={"type":"ineq","fun":limits},
                       options={"maxiter":180,"ftol":1e-12})
        reached = replay(opt.x[:8])
        kept = bool(reached["verified"] and reached["max_normalized"]<best["max_normalized"])
        if kept:
            current,best = opt.x[:8],reached
        records.append({"radius":radius,"accepted":kept,"retained_max":best["max_normalized"],
                        "attempt":reached,"optimizer_success":bool(opt.success),
                        "solver_status":str(opt.message),"iterations":int(opt.nit)})
    return {"phase":block["phase_deg"],"original":original,"newton":newton,"continuation":records,
            "best":best,"verified_exact_all_five":bool(best["max_normalized"]<1e-8)}


print(json.dumps({"phases":[study(block) for block in blocks]},indent=2))
