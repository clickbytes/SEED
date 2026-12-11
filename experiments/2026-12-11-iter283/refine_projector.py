"""Fit the inverse charged projector with the original quark matching gate."""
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
    source = runpy.run_path(str(ROOT / "2026-12-11-iter282/inverse_projector.py"))
C, INV, audit = (source[key] for key in ("C", "INV", "A"))
raw = json.loads((ROOT / "2026-12-11-iter282/output-projector.txt").read_text(encoding="utf-8-sig"))


def refine(row):
    a = int(row["alignment"] == "120")
    op = row["operator"]
    signs = row["signs"]
    left = INV["up_rotation"](signs)
    desired, alpha = source["target"](a, row["orientation"])
    p = np.array(row["physical"])
    p[6] = alpha
    score = INV["SHARED"]["evaluate"](p[None,:],a,left,op)[0]
    observables = np.array([score[7],score[15],score[8],p[0],score[9],p[5],alpha])
    start = (observables-C["LOW"])/(C["HIGH"]-C["LOW"])

    @lru_cache(maxsize=32)
    def evaluate(key):
        x = np.r_[np.array(key),start[5:]]
        _, _, model, _, valid = C["evaluate"](x[None,:],left,{**row,"mirror":1},1,1,compute_holdout=False)
        score = INV["SHARED"]["evaluate"](model,a,left,op)
        gate = INV["CHECK"]["joint"](score)
        _,down,charged,_ = INV["SHARED"]["blocks"](model,op)
        ud = np.eye(3,dtype=complex)
        ud[:2,:2] = np.linalg.svd(down[0])[0][:,::-1]
        v = left.conj().T @ ud
        orient = np.imag(v[0,0]*v[1,1]*v[0,1].conjugate()*v[1,0].conjugate())*row["orientation"]
        we = np.linalg.svd(charged[0])[0][:,1]
        dist = float(np.linalg.norm(np.outer(we,we.conj())-desired))
        return dist, float(gate[0]), model[0], bool(valid[0]), orient

    def objective(x):
        return evaluate(tuple(x))[0]**2

    def constraints(x):
        _, g, model, valid, sign = evaluate(tuple(x))
        return [1-g-1e-10, 2-model[2]-1e-10, 1 if valid else -1, sign]

    guess = np.clip(start[:5],0,1)
    baseline = evaluate(tuple(guess))
    np.testing.assert_allclose(baseline[0],row["projector_distance"],atol=1e-8,rtol=0)
    opt = minimize(objective,guess,method="SLSQP",bounds=[(0,1)]*5,
                   constraints={"type":"ineq","fun":constraints},options={"maxiter":200,"ftol":1e-14})
    best = opt.x if min(constraints(opt.x)) >= -1e-10 and objective(opt.x) <= objective(guess) else guess
    dist, gate, model, valid, sign = evaluate(tuple(best))
    check = audit["forward_gate_and_determinant"](model,left,a,op,signs)
    leptons = audit["observe"](model[None,:],left,a,op)
    np.testing.assert_allclose(gate,check["independent_gate"],atol=1e-8,rtol=0)
    residuals = np.array([leptons["delta_from_j_and_moduli_deg"]-255.76433268967656,
                          leptons["mee_meV"]-3,*(
                              np.array(check["mixing_angles"])-[.31532485169015323,.447,.02270457184752106])])
    scaled = abs(residuals)/[.1,.001,.0001,.0001,.00001]
    return {"alignment": row["alignment"],"operator":op,"signs":signs,
            "gate":gate,"distance":dist,"solver_success":bool(opt.success),"scaled_residuals":scaled.tolist(),
            "physical":model.tolist(),"verified_hit":bool(valid and sign>0 and gate<=1 and model[2]<=2 and
                                                        dist<1e-7 and max(scaled)<=1)}


print(json.dumps([refine(row) for row in raw],indent=2))
