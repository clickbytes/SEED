"""Use signed smooth physical inequalities to refine the alignment-120 crossing."""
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
SHARED, JOINT = INV["SHARED"], INV["CHECK"]
low, high = SHARED["LOW"][:5], SHARED["HIGH"][:5]


def refine(row):
    op, signs = row["operator"], row["signs"]
    a = 1
    left = INV["up_rotation"](signs)
    desired, alpha = source["target"](a, row["orientation"])
    rnu = source["r"]

    @lru_cache(maxsize=32)
    def evaluate(key):
        x = np.array(key)
        physical = np.r_[low+(high-low)*x, rnu, alpha]
        score = SHARED["evaluate"](physical[None,:], a, left, op)[0]
        _, down, charged, _ = SHARED["blocks"](physical[None,:], op)
        forward = np.array([score[7], score[15], score[8], physical[0], score[9], rnu, alpha])
        unit = (forward-C["LOW"])/(C["HIGH"]-C["LOW"])
        ud = np.eye(3,dtype=complex)
        ud[:2,:2] = np.linalg.svd(down[0])[0][:,::-1]
        v = left.conj().T@ud
        orient = np.imag(v[0,0]*v[1,1]*v[0,1].conjugate()*v[1,0].conjugate())*row["orientation"]
        we = np.linalg.svd(charged[0])[0][:,1]
        dist = float(np.linalg.norm(np.outer(we,we.conj())-desired))
        signed = score[1:7]
        held_offset = score[13:16]-JOINT["OBSERVED"]
        # Two separate linear signs for each residual replace the max/abs gate.
        constraints = np.r_[1-signed, 1+signed, 1-held_offset/(2*JOINT["ERROR_HIGH"]),
                            1+held_offset/(2*JOINT["ERROR_LOW"]), unit[:5], 1-unit[:5],
                            orient/.00003, x, 1-x]
        return dist, constraints, physical, unit, orient

    def replay(x, name, success):
        distance, margins, physical, unit, orient = evaluate(tuple(x))
        _, _, reconstructed, _, valid = C["evaluate"](
            unit[None,:], left, {**row, "mirror":1}, 1, 1, compute_holdout=False)
        model_delta = reconstructed[0]-physical
        model_delta[4] = np.angle(np.exp(1j*model_delta[4]))
        check = audit["forward_gate_and_determinant"](physical,left,a,op,signs)
        leptons = audit["observe"](physical[None,:],left,a,op)
        residuals = np.array([leptons["delta_from_j_and_moduli_deg"]-255.76433268967656,
                              leptons["mee_meV"]-3,*(
                                  np.array(check["mixing_angles"])-[.31532485169015323,.447,.02270457184752106])])
        scaled = abs(residuals)/[.1,.001,.0001,.0001,.00001]
        eligible = bool(valid[0] and orient>0 and check["independent_gate"]<=1 and physical[2]<=2 and
                        min(margins)>=-1e-10 and np.max(np.abs(model_delta))<1e-8)
        return {"operator":op,"signs":signs,"method":name,"solver_success":success,
                "gate":check["independent_gate"],"distance":distance,"scaled_residuals":scaled.tolist(),
                "observables": [leptons["delta_from_j_and_moduli_deg"],leptons["mee_meV"],*check["mixing_angles"]],
                "min_margin":float(min(margins)), "inverse_replay_max":float(max(abs(model_delta))),
                "physical":physical.tolist(),"eligible":eligible,
                "target_width_hit":bool(eligible and max(scaled)<=1),
                "verified_hit":bool(eligible and distance<1e-7 and max(scaled)<=1)}

    guess = (np.array(row["physical"][:5])-low)/(high-low)
    baseline = replay(guess,"source",None)
    np.testing.assert_allclose(baseline["distance"],row["projector_distance"],atol=1e-8,rtol=0)
    results = [baseline]
    for method, options in [("SLSQP", {"maxiter":250,"ftol":1e-13}),
                            ("COBYLA", {"maxiter":1200,"tol":1e-9, "rhobeg":.02})]:
        opt = minimize(lambda x: evaluate(tuple(x))[0]**2, guess,method=method,
                       bounds=[(0,1)]*5,
                       constraints={"type":"ineq","fun":lambda x: evaluate(tuple(x))[1]-1e-9},
                       options=options)
        results.append(replay(opt.x,method,bool(opt.success)))
    return results


rows = [result for row in raw if row["alignment"]=="120" for result in refine(row)]
eligible = [row for row in rows if row["eligible"]]
print(json.dumps({"best":min(eligible,key=lambda x:x["distance"]) if eligible else None,
                  "trials":rows}, indent=2))
