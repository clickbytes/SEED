"""Profile the internal down normalization with exact common neutrino states."""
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
rows = json.loads((ROOT / "2026-12-11-iter289/output-charged-curve.txt")
                  .read_text(encoding="utf-8-sig"))["rows"]


def chart(kin, start):
    a = int(start["alignment"]==120)
    op, signs, orientation = (start[k] for k in ("operator","signs","orientation"))
    left = INV["up_rotation"](signs)
    point = np.array(start["physical"])
    charged = SHARED["blocks"](point[None,:],op)[2][0]
    f = np.linalg.svd(charged)[0][:,1]
    P = np.outer(f,f.conj())

    @lru_cache(maxsize=24)
    def evaluate(key):
        p = B["recover"](np.array([key]),op,P,point[6],kin["r"])[0]
        score = SHARED["evaluate"](p[None,:],a,left,op)[0]
        _, down, _, _ = SHARED["blocks"](p[None,:],op)
        U, s, _ = np.linalg.svd(down[0])
        D = np.eye(3,dtype=complex)
        D[:2,:2] = U[:,::-1]
        V = left.conj().T@D
        orient = (V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag*orientation
        held = score[13:16]-JOINT["OBSERVED"]
        observed = np.r_[score[[7,15,8]],p[0],score[9],p[5],p[6]]
        unit = (observed-C["LOW"])/(C["HIGH"]-C["LOW"])
        constraints = np.r_[1-score[1:7],1+score[1:7],1-held/(2*JOINT["ERROR_HIGH"]),
                            1+held/(2*JOINT["ERROR_LOW"]),1-p[2]/2,
                            unit[:5],1-unit[:5],orient/.00003]
        return s[0], constraints, p, unit

    def audit_point(x):
        ys, limits, p, unit = evaluate(tuple(x))
        group = {"alignment":str(start["alignment"]),"signs":signs,"mirror":1,"root":1,"operator":op}
        _,_,reconstructed,_,valid = C["evaluate"](unit[None,:],left,group,1,1,compute_holdout=False)
        delta = reconstructed[0]-p
        delta[4] = np.angle(np.exp(1j*delta[4]))
        ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
        obs = audit["observe"](p[None,:],left,a,op)
        mass = obs["mee_meV"]*np.sqrt(kin["atmospheric_eV2"]/.002514)
        residuals = np.r_[obs["delta_from_j_and_moduli_deg"]-kin["delta_deg"],mass-3,
                          np.array(ind["mixing_angles"])-[kin["solar_sin2"],.447,.02270457184752106]]
        valid = bool(valid[0] and max(abs(delta))<1e-8 and min(limits)>=-1e-10 and
                     obs["jpmns_orientation"]==orientation and ind["independent_gate"]<=1 and p[2]<=2 and
                     abs(residuals[0])<1e-7 and max(abs(residuals[1:]))<1e-8)
        return {"ys":float(ys),"gate":ind["independent_gate"],"heavy_ratio":float(p[2]),"verified":valid,
                "inverse_replay_max":float(max(abs(delta))),"target_error":residuals.tolist(),
                "physical":p.tolist(),"unit":x.tolist()}

    return evaluate,audit_point


def variation(kin):
    work = []
    for start in [x for x in kin["trials"] if x["verified"]]:
        run,audit_point = chart(kin,start)
        baseline = audit_point(np.array(start["unit"]))
        assert baseline["verified"]
        extrema = [baseline]
        attempts = []
        for sense in (1,-1):
            fit = minimize(lambda x:sense*run(tuple(x))[0],np.array(start["unit"]),method="SLSQP",
                           bounds=[(0,1)]*4,constraints={"type":"ineq","fun":lambda x:run(tuple(x))[1]-1e-8},
                           options={"maxiter":160,"ftol":1e-12})
            candidate = audit_point(fit.x) | {"sense":"min" if sense==1 else "max",
                                             "optimizer_success":bool(fit.success),"message":str(fit.message)}
            attempts.append(candidate)
            if candidate["verified"]:
                extrema.append(candidate)
        work.append((start,run,audit_point,extrema,attempts))
    out = {}
    for a in (102,120):
        points = [p for start,_,_,found,_ in work if start["alignment"]==a for p in found]
        out[str(a)] = [min(p["ys"] for p in points),max(p["ys"] for p in points)]
    equality = []
    if max(out["102"][0],out["120"][0]) <= min(out["102"][1],out["120"][1]):
        choices = [(abs(p["ys"]-q["ys"]), i,j,p,q)
                   for i,(l,_,_,lp,_) in enumerate(work) if l["alignment"]==102
                   for j,(r,_,_,rp,_) in enumerate(work) if r["alignment"]==120
                   for p in lp for q in rp]
        for _,i,j,p,q in sorted(choices,key=lambda x:x[0])[:2]:
            one,two = work[i],work[j]
            def difference(x):
                return one[1](tuple(x[:4]))[0]-two[1](tuple(x[4:]))[0]
            fit = minimize(lambda x:difference(x)**2,np.r_[p["unit"],q["unit"]],method="SLSQP",
                           bounds=[(0,1)]*8,constraints={"type":"ineq","fun":lambda x:np.r_[
                               one[1](tuple(x[:4]))[1],two[1](tuple(x[4:]))[1]]-1e-8},
                           options={"maxiter":160,"ftol":1e-15})
            left,right = one[2](fit.x[:4]),two[2](fit.x[4:])
            equality.append({"difference":difference(fit.x),"102":left,"120":right,
                             "verified_equal":bool(left["verified"] and right["verified"] and
                                                   abs(difference(fit.x))<1e-8)})
    return {"r":kin["r"],"reached_envelopes":out,"common_scale_attempts":equality,
            "runs":[{"alignment":start["alignment"],"signs":start["signs"],"attained":found,"attempts":attempts}
                    for start,_,_,found,attempts in work]}


print(json.dumps({"results":[variation(kin) for kin in rows
                            if kin["r"] in (.0297,.0299,.0302) and kin["pair"]]},indent=2))
