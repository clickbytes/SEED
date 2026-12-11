"""Reconstruct a joint interior witness for alignment 120."""
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
starts = json.loads((ROOT / "2026-12-11-iter235" / "output-balanced.txt").read_text(encoding="utf-8-sig"))
check, audit = base["CHECK"], base["AUDIT"]
op = base["OPERATOR"]


def all_slacks(delta, angles, mass, gate, point):
    solar, atm, reactor = angles
    scaled = (np.array([delta, atm, reactor, solar])-base["TARGETS"])/base["TOLS"]
    ratio_scaled = (point[5]-.0299)/.0009
    mass_scaled = (mass-3.000)/.001
    symmetric = np.r_[scaled, mass_scaled, ratio_scaled]
    return np.r_[1-symmetric, 1+symmetric, 1-gate, 1-point[2]/2]


def fit(start):
    group = {"alignment": "120", "signs": start["signs"], "mirror": 1, "root": 1, "operator": op}
    left = check["INVERSE"]["up_rotation"](start["signs"])
    cache = {}

    def evaluate(unit):
        key = unit.tobytes()
        if key not in cache:
            _, gate, model, observed, valid = check["evaluate"](unit[None, :], left, group, 1, 0, np.zeros(1))
            scored = check["INVERSE"]["SHARED"]["evaluate"](model, 1, left, op, np.zeros(1))
            angles = scored[0, 10:13]
            cache[key] = (all_slacks(observed[0, 0], angles, observed[0, 1], gate[0], model[0]),
                          model[0], bool(valid[0]), float(observed[0, 1]))
        return cache[key]

    def constraint(x):
        slacks, _, valid, _ = evaluate(x[:-1])
        return np.r_[slacks-x[-1], 1 if valid else -1]

    result = minimize(lambda x: -x[-1], np.r_[start["unit"], 0.],
                      method="SLSQP", bounds=[(0, 1)]*8,
                      constraints=[{"type": "ineq", "fun": constraint}],
                      options={"maxiter": 180, "ftol": 1e-12})
    _, point, valid, mass = evaluate(result.x[:-1])
    inv = audit["forward_gate_and_determinant"](point, left, 1, op, start["signs"], 0.)
    obs = audit["observe"](point[None, :], left, 1, op, 0.)
    gate = inv["independent_gate"]
    slacks = all_slacks(obs["delta_from_j_and_moduli_deg"], inv["mixing_angles"], obs["mee_meV"], gate, point)
    fractional = np.r_[np.minimum(slacks[:6], slacks[6:12]), slacks[12:]]
    verified = bool(valid and abs(mass-obs["mee_meV"]) < 1e-8 and min(fractional) > .0001)
    return {"start": start["start"], "seed": start["seed"], "signs": start["signs"],
            "unit": result.x[:-1].tolist(), "physical": point.tolist(),
            "optimizer_success": bool(result.success), "optimizer_message": str(result.message),
            "iterations": int(result.nit), "evaluations": len(cache),
            "reconstructed_delta_deg": obs["delta_from_j_and_moduli_deg"],
            "reconstructed_angles_sin2": inv["mixing_angles"], "mass_meV": obs["mee_meV"], "gate": gate,
            "fractional_slacks": fractional.tolist(), "joint_slack": float(min(fractional)),
            "mass_margin_meV": min(obs["mee_meV"]-2.999, 3.001-obs["mee_meV"]),
            "ratio_margin": float(min(point[5]-.029, .0308-point[5])),
            "heavy_margin": float(2-point[2]), "gate_margin": 1-gate, "verified": verified}


rows = [fit(row) for row in starts["trials"] if row["verified"]]
verified = [r for r in rows if r["verified"]]
print(json.dumps({"slack_order": ["delta", "atmospheric", "reactor", "solar", "mass", "ratio", "gate", "heavy"],
                  "best": max(verified, key=lambda x: x["joint_slack"]) if verified else None,
                  "verified_count": len(verified), "trials": rows}, indent=2))
