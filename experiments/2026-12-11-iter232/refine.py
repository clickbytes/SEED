"""Constrained local refinement of all feasible alignment-120 starts from 224."""
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
prior = HERE.parent / "2026-12-11-iter224"
base = runpy.run_path(str(prior / "profile_max_mee.py"))
check, audit = base["CHECK"], base["AUDIT"]
source = json.loads((prior / "results.json").read_text())


def refine(start):
    group = {name: start[name] for name in ("alignment", "signs", "mirror", "root")}
    group["operator"] = base["OPERATOR"]
    left = check["INVERSE"]["up_rotation"](start["signs"])
    cache = {}

    def evaluate(unit):
        key = unit.tobytes()
        if key not in cache:
            points = unit[None, :]
            _, gate, model, lepton, valid = check["evaluate"](points, left, group, group["root"], 0, np.zeros(1))
            scored = check["INVERSE"]["SHARED"]["evaluate"](model, 1, left, group["operator"], np.zeros(1))
            solar, atmospheric, reactor = scored[0, 10:13]
            residuals = (np.array([lepton[0, 0], atmospheric, reactor, solar])-base["TARGETS"])/base["TOLS"]
            margins = np.r_[1-1e-8-residuals, 1-1e-8+residuals, 1-1e-8-gate[0],
                            2-1e-8-model[0, 2], 1 if valid[0] else -1]
            cache[key] = (float(lepton[0, 1]), margins, model[0])
        return cache[key]

    result = minimize(lambda x: -evaluate(x)[0], np.array(start["unit_coordinates"]),
                      method="SLSQP", bounds=[(0, 1)]*7,
                      constraints=[{"type": "ineq", "fun": lambda x: evaluate(x)[1]}],
                      options={"maxiter": 180, "ftol": 1e-12})
    mass, margins, physical = evaluate(result.x)
    independent = audit["observe"](physical[None, :], left, 1, group["operator"], 0.)
    independent.update(audit["forward_gate_and_determinant"](physical, left, 1, group["operator"], start["signs"], 0.))
    solar, atmospheric, reactor = independent["mixing_angles"]
    residuals = (np.array([independent["delta_from_j_and_moduli_deg"], atmospheric, reactor, solar])
                 - base["TARGETS"])/base["TOLS"]
    agrees = abs(independent["mee_meV"]-mass) < 1e-8
    verified = bool(agrees and min(margins) >= -1e-8 and independent["independent_gate"] <= 1
                    and max(abs(residuals)) <= 1 and physical[2] <= 2
                    and .029 <= physical[5] <= .0308)
    return {"start": start["anchor_id"], "seed": start["seed"], "initial_mass_meV": start["m_bb_meV"],
            "unit": result.x.tolist(), "physical": physical.tolist(), "success": bool(result.success),
            "message": str(result.message), "iterations": int(result.nit), "evaluations": len(cache),
            "mass_meV": mass, "residuals": residuals.tolist(), "min_buffered_margin": float(min(margins)),
            "audit": independent, "verified": verified}


rows = [refine(row) for row in source["trials"] if row["alignment"] == "120" and row["feasible"]]
verified = [row for row in rows if row["verified"]]
best = max(verified, key=lambda row: row["mass_meV"]) if verified else None
print(json.dumps({"best": best, "trials": rows}, indent=2))
