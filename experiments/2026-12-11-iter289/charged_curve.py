"""Verify exact common-input charged completions along the reflected curve."""
import contextlib
from functools import lru_cache
import io
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(ROOT / "2026-12-11-iter286/invert_charged.py"))
C, INV, audit = B["C"], B["INV"], B["audit"]
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
with contextlib.redirect_stdout(io.StringIO()):
    crossing = runpy.run_path(str(ROOT / "2026-12-11-iter277/reflection.py"))
diff, masses, solar_angle = (crossing[k] for k in ("difference", "masses", "solar_angle"))
atm, reactor = crossing["atm"], crossing["reactor"]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


rectangles = read(261, "output-rectangles.txt")["rectangles"]
starts = read(286, "output-inverse.txt")
starts120 = [x for x in starts if x["alignment"]==120][:8]
starts102 = [x for x in starts if x["alignment"]==102 and x["hit"]][:4]


def kinematics(r):
    lo, hi = 250., 260.
    flo = diff(r, lo, 1, -1)
    assert flo*diff(r, hi, 1, -1) < 0
    for _ in range(43):
        middle = (lo+hi)/2
        if diff(r, middle, 1, -1)*flo > 0:
            lo = middle
        else:
            hi = middle
    delta = (lo+hi)/2
    one, two = masses(r, delta, 0)[1], masses(r, delta, 1)[-1]
    np.testing.assert_allclose(one, two, atol=1e-10, rtol=0)
    atm_scale = .002514*(3/one)**2
    sol_scale = r*atm_scale
    inside = [f'{rect["fit_atmospheric"]}/{rect["width_convention"]}' for rect in rectangles
              if rect["atmospheric_eV2"][0] <= atm_scale <= rect["atmospheric_eV2"][1] and
              rect["solar_eV2"][0] <= sol_scale <= rect["solar_eV2"][1]]
    return {"r": r, "delta_deg": delta, "solar_sin2": float(solar_angle(delta)),
            "atmospheric_eV2": atm_scale, "solar_eV2": sol_scale, "matching_marginal_rectangles": inside}


def desired(kin, alignment, orientation):
    r, delta, solar = kin["r"], kin["delta_deg"], kin["solar_sin2"]
    s12,s23,s13 = np.sqrt([solar,atm,reactor])
    c12,c23,c13 = np.sqrt(1-np.array([solar,atm,reactor]))
    p = np.exp(1j*np.deg2rad(delta)*orientation)
    V = np.array([[c12*c13,s12*c13,s13*p.conjugate()],
                  [-s12*c23-c12*s23*s13*p,c12*c23-s12*s23*s13*p,s23*c13],
                  [s12*s23-c12*c23*s13*p,-c12*s23-s12*c23*s13*p,c23*c13]])
    S = r*5/6+(1-r)*abs(V[2,2])**2
    c,k = 1+r-S, 5*r/36
    l3 = 4/(c+np.sqrt(c*c-8*k)) if alignment==0 else 2/S
    eps = l3*np.sqrt(r)/6
    alpha = (-1 if alignment else 1)*orientation*np.arccos(((1+r)*l3-4-25*eps*eps)/(8*eps))
    a = np.array([0,1,-1])
    b = np.array([1,2,0]) if alignment else np.array([1,0,2])
    U,_,_ = audit["takagi_by_hermitian_eigensystem"](np.outer(a,a)+eps*np.exp(1j*alpha)*np.outer(b,b))
    phases = U[2]/V[2]
    np.testing.assert_allclose(abs(phases),1,atol=1e-10)
    W = U@(V*phases[None,:]).conj().T
    np.testing.assert_allclose(W[2],[0,0,1],atol=1e-10)
    f = W[:2,0]
    return np.outer(f,f.conj()), alpha%(2*np.pi)


def solve(kin, start, warm):
    r = kin["r"]
    a = int(start["alignment"]==120)
    op, signs, orientation = (start[k] for k in ("operator","signs","orientation"))
    left = INV["up_rotation"](signs)
    P, alpha = desired(kin,a,orientation)

    @lru_cache(maxsize=32)
    def evaluate(key):
        p = B["recover"](np.array([key]),op,P,alpha,r)[0]
        score = SHARED["evaluate"](p[None,:],a,left,op)[0]
        _, down, _, _ = SHARED["blocks"](p[None,:], op)
        ud = np.eye(3,dtype=complex)
        ud[:2,:2] = np.linalg.svd(down[0])[0][:,::-1]
        v = left.conj().T@ud
        j = (v[0,0]*v[1,1]*v[0,1].conjugate()*v[1,0].conjugate()).imag
        held = score[13:16]-JOINT["OBSERVED"]
        g = np.r_[score[1:7],-score[1:7],held/(2*JOINT["ERROR_HIGH"]),
                  -held/(2*JOINT["ERROR_LOW"]),p[2]/2]
        observable = np.array([score[7],score[15],score[8],p[0],score[9],p[5],p[6]])
        chart = (observable-C["LOW"])/(C["HIGH"]-C["LOW"])
        physical_limits = np.r_[chart[:5],1-chart[:5],orientation*j/.00003]
        return p, g, physical_limits, chart

    initial = min((np.array(u) for u in (warm, start["unit"]) if u is not None),
                  key=lambda u: max(evaluate(tuple(u))[1])+
                  20*max(0.,-min(evaluate(tuple(u))[2])))
    start_score = max(evaluate(tuple(initial))[1])

    def constraints(w):
        _, g, physical_limits, _ = evaluate(tuple(w[:4]))
        return np.r_[w[4]-g,physical_limits]

    opt = minimize(lambda v:v[4],np.r_[initial,start_score],method="SLSQP",
                   bounds=[(0,1)]*4+[(0,None)],constraints={"type":"ineq","fun":constraints},
                   options={"maxiter":180,"ftol":1e-12})
    p, g, limits, chart = evaluate(tuple(opt.x[:4]))
    group = {"alignment":str(start["alignment"]),"signs":signs,"mirror":1,"root":1,"operator":op}
    _,_,replay,_,valid = C["evaluate"](chart[None,:],left,group,1,1,compute_holdout=False)
    model_error = replay[0]-p
    model_error[4] = np.angle(np.exp(1j*model_error[4]))
    ind = audit["forward_gate_and_determinant"](p,left,a,op,signs)
    lep = audit["observe"](p[None,:],left,a,op)
    actual_mass = lep["mee_meV"]*np.sqrt(kin["atmospheric_eV2"]/.002514)
    residual = np.r_[lep["delta_from_j_and_moduli_deg"]-kin["delta_deg"],
                     actual_mass-3,np.array(ind["mixing_angles"])-[kin["solar_sin2"],atm,reactor]]
    objective = max(ind["independent_gate"],p[2]/2)
    verified = bool(valid[0] and max(abs(model_error))<1e-8 and min(limits)>=-1e-10 and
                    lep["jpmns_orientation"]==orientation and objective<=1 and abs(residual[0])<1e-7 and
                    max(abs(residual[1:]))<1e-8)
    return {"alignment":start["alignment"],"operator":op,"signs":signs,"orientation":orientation,
            "unit":opt.x[:4].tolist(),"physical":p.tolist(),"start_loss":float(start_score),
            "loss":float(objective),"gate":ind["independent_gate"],"heavy":float(p[2]),
            "minimum_chart_margin":float(min(limits)),"inverse_replay_max":float(max(abs(model_error))),
            "projected_residuals":residual.tolist(),"verified":verified,"success":bool(opt.success),
            "iterations":int(opt.nit),"optimizer_message":str(opt.message)}


if __name__ == "__main__":
    warm120 = [None]*len(starts120)
    warm102 = [None]*len(starts102)
    rows = []
    for r in (.0290,.0293,.02945,.0295,.02957908008546,.0296,.0297,.0299,.0302,.0305,.0308):
        kin = kinematics(r)
        results = [solve(kin,start,warm) for start,warm in zip(starts120,warm120)]
        warm120 = [point["unit"] for point in results]
        if any(point["verified"] for point in results):
            other = [solve(kin,start,warm) for start,warm in zip(starts102,warm102)]
            warm102 = [point["unit"] for point in other]
            results.extend(other)
        rows.append(kin|{"pair":all(any(p["verified"] and p["alignment"]==align for p in results) for align in (102,120)),
                         "trials":results})
    print(json.dumps({"rows":rows},indent=2))
