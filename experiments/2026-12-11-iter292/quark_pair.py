"""Fit the simultaneous quark quantities for saved common-neutrino pairs."""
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
width = np.array([3*SHARED["CKM_WIDTH"][0], 2*JOINT["ERROR_LOW"][2], 2*JOINT["ERROR_LOW"][0]])
labels = ["Vus","Vtd_over_Vts","alpha_deg","gamma_deg","md_over_ms","Q","heavy_ratio"]


def select(kin, signs):
    pair = []
    for alignment in (102,120):
        hits = [x for x in kin["trials"] if x["verified"] and x["alignment"]==alignment and x["signs"]==signs]
        assert hits
        pair.append(min(hits,key=lambda x:x["loss"]))
    return pair


def charged_projector(p, op):
    charged = SHARED["blocks"](p[None,:],op)[2][0]
    f = np.linalg.svd(charged)[0][:,1]
    return np.outer(f,f.conj())


def qvector(score, p):
    return np.r_[score[[7,15,13,14,8,9]],p[2]]


def solve(kin, signs, optimize):
    starts = select(kin, signs)
    left = INV["up_rotation"](signs)
    op = starts[0]["operator"]
    assert starts[1]["operator"]==op
    physical = [np.array(x["physical"]) for x in starts]
    projectors = [charged_projector(p,op) for p in physical]

    @lru_cache(maxsize=32)
    def evaluate(key):
        obs, feasible, models, charts = [], [], [], []
        for a in range(2):
            p = B["recover"](np.array([key[4*a:4*(a+1)]]),op,projectors[a],physical[a][6],kin["r"])[0]
            score = SHARED["evaluate"](p[None,:],a,left,op)[0]
            _, down, _, _ = SHARED["blocks"](p[None,:],op)
            D = np.eye(3,dtype=complex)
            D[:2,:2] = np.linalg.svd(down[0])[0][:,::-1]
            V = left.conj().T@D
            j = (V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag
            held = score[13:16]-JOINT["OBSERVED"]
            observable = np.array([score[7],score[15],score[8],p[0],score[9],p[5],p[6]])
            chart = (observable-C["LOW"])/(C["HIGH"]-C["LOW"])
            feasible.extend(np.r_[1-score[1:7],1+score[1:7],1-held/(2*JOINT["ERROR_HIGH"]),
                                 1+held/(2*JOINT["ERROR_LOW"]),1-p[2]/2,
                                 chart[:5],1-chart[:5],starts[a]["orientation"]*j/.00003])
            charts.append(chart)
            obs.append(qvector(score,p))
            models.append(p)
        return (np.array(obs[0])-obs[1]), np.array(feasible), models, charts

    start = np.r_[starts[0]["unit"],starts[1]["unit"]]
    first, *_ = evaluate(tuple(start))
    if optimize:
        def constraints(x):
            residual, valid, *_ = evaluate(tuple(x[:8]))
            scaled = residual[:3]/width
            return np.r_[x[8]-scaled,x[8]+scaled,valid-1e-8]
        result = minimize(lambda x:x[8],np.r_[start,max(abs(first[:3]/width))],method="SLSQP",
                          bounds=[(0,1)]*8+[(0,None)],constraints={"type":"ineq","fun":constraints},
                          options={"maxiter":180,"ftol":1e-12})
        endpoint = result.x[:8]
        solver = {"success":bool(result.success),"message":str(result.message),"iterations":int(result.nit)}
    else:
        endpoint, solver = start, None
    residual, margins, models, charts = evaluate(tuple(endpoint))
    replay = []
    for a,(p,chart) in enumerate(zip(models,charts)):
        group = {"alignment":"120" if a else "102","signs":signs,"mirror":1,"root":1,"operator":op}
        _,_,restored,_,valid = C["evaluate"](chart[None,:],left,group,1,1,compute_holdout=False)
        chart_error = restored[0]-p
        chart_error[4] = np.angle(np.exp(1j*chart_error[4]))
        ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
        lep = audit["observe"](p[None,:],left,a,op)
        mass = lep["mee_meV"]*np.sqrt(kin["atmospheric_eV2"]/.002514)
        target_error = np.r_[lep["delta_from_j_and_moduli_deg"]-kin["delta_deg"],
                            mass-3,np.array(ind["mixing_angles"])-[kin["solar_sin2"],.447,.02270457184752106]]
        physical_pass = bool(valid[0] and max(abs(chart_error))<1e-8 and
                             lep["jpmns_orientation"]==starts[a]["orientation"] and
                             ind["independent_gate"]<=1 and p[2]<=2 and abs(target_error[0])<1e-7 and
                             max(abs(target_error[1:]))<1e-8)
        replay.append({"physical":p.tolist(),"gate":ind["independent_gate"],"heavy_ratio":float(p[2]),
                       "chart_error_max":float(max(abs(chart_error))),"target_error":target_error.tolist(),
                       "physical_pass":physical_pass})
    return {"r":kin["r"],"signs":signs,"method":"SLSQP" if optimize else "saved",
            "q_difference_102_minus_120":dict(zip(labels,residual.tolist())),
            "max_normalized_primary_difference":float(max(abs(residual[:3]/width))),
            "epigraph_minimum_feasibility_margin":float(min(margins)),
            "verified_pair":all(x["physical_pass"] for x in replay),"solver":solver,"replay":replay}


saved = [solve(row,[1,-1],False) for row in rows if row["pair"]]
fits = [solve(row,signs,True) for row in rows if row["r"] in (.0297,.0299,.0302)
        for signs in ([1,-1],[-1,-1])]
print(json.dumps({"normalizations":width.tolist(),"saved":saved,"fits":fits},indent=2))
