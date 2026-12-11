"""Refine the near-boundary exact crossing by minimizing the largest gate."""
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

root = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(root / "2026-12-11-iter286/invert_charged.py"))
A, source, INV = (B[key] for key in ("audit", "source", "INV"))
data = json.loads((root / "2026-12-11-iter286/output-inverse.txt").read_text(encoding="utf-8-sig"))
rows = []
for row in [candidate for candidate in data if candidate["alignment"] == 120][:8]:
    op, signs, orientation = (row[k] for k in ("operator","signs","orientation"))
    left = INV["up_rotation"](signs)
    desired, alpha = source["target"](1,orientation)
    args = op,1,left,orientation,desired,alpha

    def constraints(w):
        _, gate, point, j = B["evaluate"](w[None,:4],*args)
        return [w[4]-gate[0],w[4]-point[0,2]/2,j[0]*orientation]

    start = np.r_[row["unit"],row["loss"]]
    opt = minimize(lambda w:w[4],start,bounds=[(0,1)]*4+[(0,None)],method="SLSQP",
                   constraints={"type":"ineq","fun":constraints},options={"maxiter":200,"ftol":1e-13})
    loss, gate, point, j = B["evaluate"](opt.x[None,:4],*args)
    if loss[0] > row["loss"]:
        loss,gate,point,j = B["evaluate"](start[None,:4],*args)
    model = point[0]
    independent = A["forward_gate_and_determinant"](model,left,1,op,signs)
    lep = A["observe"](point,left,1,op)
    assert abs(gate[0]-independent["independent_gate"])<1e-8
    verified = bool(gate[0]<=1 and model[2]<=2 and j[0]*orientation>0)
    if verified:
        np.testing.assert_allclose(independent["mixing_angles"],
                                    [.31532485169015323,.447,.02270457184752106],atol=1e-8,rtol=0)
        assert abs(lep["mee_meV"]-3)<1e-8 and abs(lep["delta_from_j_and_moduli_deg"]-255.76433268967656)<1e-7
    rows.append({"operator":op,"signs":signs,"orientation":orientation,"loss":float(loss[0]),
                 "gate":float(gate[0]),"heavy":float(model[2]),"verified":verified,
                 "physical":model.tolist(),"opt_success":bool(opt.success),"audit":independent|lep})
print(json.dumps(sorted(rows,key=lambda row:row["loss"]),indent=2))
