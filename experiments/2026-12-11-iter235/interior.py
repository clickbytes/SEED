"""Maximize the common angle/phase slack without sacrificing the target mass."""
import json
import runpy
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
profile = json.loads((ROOT / "2026-12-11-iter224" / "results.json").read_text())
starts = json.loads((ROOT / "2026-12-11-iter232" / "output-refinement.txt").read_text(encoding="utf-8-sig"))
original = {(r["anchor_id"], r["seed"]): r for r in profile["trials"]}
check, audit = base["CHECK"], base["AUDIT"]
BALANCED = "--balanced" in sys.argv
MASS_BUFFER = 0.0001 if BALANCED else 1e-8
UNIT_RATIO_CAP = 1 - 1e-6/(.0308-.029) if BALANCED else 1.


def refine(start):
    source = original[start["start"], start["seed"]]
    group = {name: source[name] for name in ("alignment", "signs", "mirror", "root")}
    group["operator"] = base["OPERATOR"]
    left = check["INVERSE"]["up_rotation"](source["signs"])
    cache = {}

    def evaluate(unit):
        key = unit.tobytes()
        if key not in cache:
            _, gate, model, observed, valid = check["evaluate"](unit[None, :], left, group, group["root"], 0, np.zeros(1))
            scored = check["INVERSE"]["SHARED"]["evaluate"](model, 1, left, group["operator"], np.zeros(1))
            solar, atmospheric, reactor = scored[0, 10:13]
            res = (np.array([observed[0, 0], atmospheric, reactor, solar])-base["TARGETS"])/base["TOLS"]
            cache[key] = (float(observed[0, 1]), res, float(gate[0]), model[0], bool(valid[0]))
        return cache[key]

    def constraint(x):
        mass, res, gate, point, valid = evaluate(x[:-1])
        return np.r_[1-x[-1]-res, 1-x[-1]+res, (mass-2.999-MASS_BUFFER)/.001,
                     (3.001-MASS_BUFFER-mass)/.001, 1-gate, 2-point[2], 1 if valid else -1]

    result = minimize(lambda x: -x[-1], np.r_[start["unit"], 0.],
                      method="SLSQP", bounds=[(0, 1)]*5+[(0, UNIT_RATIO_CAP)]+[(0, 1)]*2,
                      constraints=[{"type": "ineq", "fun": constraint}],
                      options={"maxiter": 180, "ftol": 1e-12})
    mass, _, _, point, valid = evaluate(result.x[:-1])
    m = audit["observe"](point[None, :], left, 1, group["operator"], 0.)
    independent = audit["forward_gate_and_determinant"](point, left, 1, group["operator"], source["signs"], 0.)
    solar, atm, reactor = independent["mixing_angles"]
    res = (np.array([m["delta_from_j_and_moduli_deg"], atm, reactor, solar])-base["TARGETS"])/base["TOLS"]
    slack = float(1 - max(abs(res)))
    gate = independent["independent_gate"]
    mass_margin = min(m["mee_meV"]-2.999, 3.001-m["mee_meV"])
    verified = bool(valid and abs(mass-m["mee_meV"]) < 1e-8 and slack >= .0001 and mass_margin > 1e-9
                    and gate <= 1 and point[2] <= 2 and .029 <= point[5] <= .0308)
    if BALANCED:
        verified = bool(verified and mass_margin >= .0000999 and .0308-point[5] >= .000000999)
    return {"start": start["start"], "seed": start["seed"], "signs": source["signs"],
            "unit": result.x[:-1].tolist(), "physical": point.tolist(),
            "optimizer_success": bool(result.success), "optimizer_message": str(result.message),
            "iterations": int(result.nit), "evaluations": len(cache),
            "optimizer_slack": float(result.x[-1]), "verified_slack": slack, "scaled_residuals": res.tolist(),
            "mass_meV": m["mee_meV"], "mass_margin_meV": mass_margin, "gate": gate, "verified": verified}


rows = [refine(row) for row in starts["trials"] if row["verified"]]
verified = [r for r in rows if r["verified"]]
print(json.dumps({"best": max(verified, key=lambda x: x["verified_slack"]) if verified else None,
                  "verified_count": len(verified), "balanced": BALANCED, "trials": rows}, indent=2))
