"""Fit the exact midpoint with a signed effective deformation, and audit it."""
import json
import runpy
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
ladder_base = runpy.run_path(str(ROOT / "2026-12-11-iter236" / "tolerance_ladder.py"))
check, audit = base["CHECK"], base["AUDIT"]


def read(round_number, name):
    return json.loads((ROOT / f"2026-12-11-iter{round_number}" / name)
                      .read_text(encoding="utf-8-sig"))


def solve(unit, signs, direction, mode="exact"):
    group = {"alignment": "120", "signs": signs, "root": 1, "mirror": 1, "operator": base["OPERATOR"]}
    left = check["INVERSE"]["up_rotation"](signs)
    cache = {}

    def evaluate(x):
        key = x.tobytes()
        if key not in cache:
            eta_deg = direction*float(x[7]) if direction else 0.
            eta = np.deg2rad(eta_deg)
            _, gate, model, observed, valid = check["evaluate"](x[None, :7], left, group, 1, 0, np.array([eta]))
            solar, atm, reactor = check["INVERSE"]["SHARED"]["evaluate"](
                model, 1, left, group["operator"], np.array([eta]))[0, 10:13]
            angle_res = (np.array([observed[0, 0], atm, reactor, solar])-base["TARGETS"])/base["TOLS"]
            limits = np.array([1-gate[0], 2-model[0, 2], 1 if valid[0] else -1])
            cache[key] = (float(observed[0, 1]), angle_res, limits, model[0], eta_deg, bool(valid[0]))
        return cache[key]

    def equalities(x):
        mass, angles, *_ = evaluate(x)
        if direction and mode == "exact":
            return np.r_[angles[:3], (mass-3)/.001]
        return angles[:3]

    initial = np.r_[unit, 0.] if direction else unit
    eta_bound = (-2., 2.) if mode == "mass" else (0., 2.)
    bounds = [(0., 1.)]*7 + ([eta_bound] if direction else [])
    objective = (lambda x: x[7]) if direction and mode == "exact" else (lambda x: -evaluate(x)[0])
    result = minimize(objective, initial, method="SLSQP", bounds=bounds,
                      constraints=[{"type": "eq", "fun": equalities},
                                   {"type": "ineq", "fun": lambda x: evaluate(x)[2]-1e-8}],
                      options={"maxiter": 180, "ftol": 1e-12})
    mass, _, _, model, eta_deg, valid = evaluate(result.x)
    eta = np.deg2rad(eta_deg)
    ind = audit["forward_gate_and_determinant"](model, left, 1, group["operator"], signs, eta)
    check_mass = audit["observe"](model[None, :], left, 1, group["operator"], eta)
    solar, atm, reactor = ind["mixing_angles"]
    residuals = (np.array([check_mass["delta_from_j_and_moduli_deg"], atm, reactor, solar])
                 - base["TARGETS"])/base["TOLS"]
    mass_residual = check_mass["mee_meV"]-3.
    verified = bool(valid and abs(check_mass["mee_meV"]-mass) < 1e-9 and
                    max(abs(residuals)) <= 1e-7 and ind["independent_gate"] <= 1 and
                    model[2] <= 2 and .029 <= model[5] <= .0308)
    return {"signs": signs, "direction": direction, "unit": result.x[:7].tolist(),
            "physical": model.tolist(), "eta_deg": eta_deg, "mass_meV": check_mass["mee_meV"],
            "mass_residual_meV": mass_residual, "scaled_angle_residuals": residuals.tolist(),
            "gate": ind["independent_gate"], "verified_angles_and_gate": verified,
            "verified_exact_target": bool(verified and abs(mass_residual) <= 1e-9),
            "optimizer_success": bool(result.success), "optimizer_message": str(result.message),
            "iterations": int(result.nit), "evaluations": len(cache)}


if "--mass" in sys.argv:
    prior = read(242, "output-mismatch.txt")
    rows = [solve(np.array(x["unit"]), x["signs"], 1, "mass") | {"anchor": x["anchor"]}
            for x in prior["trials"] if not x["direction"] and x["verified_angles_and_gate"]]
else:
    ladder = read(236, "output-ladder.txt")
    central = next(row for row in ladder["ladder"] if row["width"] == 0)
    best = read(238, "output-joint-margin.txt")["best"]
    rows = [solve(np.array(unit), signs, direction) | {"anchor": name}
            for name, unit, signs in [("236-central", central["unit"], ladder_base["group"]["signs"]),
                                      ("238-best", best["unit"], best["signs"])]
            for direction in (0, 1, -1)]
verified = [r for r in rows if r["verified_exact_target"]]
print(json.dumps({"best": min(verified, key=lambda x: abs(x["eta_deg"])) if verified else None,
                  "trials": rows}, indent=2))
