"""Explore how the attained alignment-120 mass changes with angular tolerances."""
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
anchor = json.loads((ROOT / "2026-12-11-iter232" / "output-refinement.txt").read_text())["best"]
trial = next(t for t in json.loads((ROOT / "2026-12-11-iter224" / "results.json").read_text())["trials"]
             if (t["anchor_id"], t["seed"]) == (anchor["start"], anchor["seed"]))
group = {name: trial[name] for name in ("alignment", "signs", "mirror", "root")}
group["operator"] = base["OPERATOR"]
check, audit = base["CHECK"], base["AUDIT"]
left = check["INVERSE"]["up_rotation"](group["signs"])
cache = {}


def residuals(delta, solar, atmospheric, reactor):
    return (np.array([delta, atmospheric, reactor, solar])-base["TARGETS"])/base["TOLS"]


def evaluate(unit):
    key = unit.tobytes()
    if key not in cache:
        _, gate, model, obs, valid = check["evaluate"](unit[None, :], left, group, group["root"], 0, np.zeros(1))
        solar, atmospheric, reactor = check["INVERSE"]["SHARED"]["evaluate"](
            model, 1, left, group["operator"], np.zeros(1))[0, 10:13]
        cache[key] = (float(obs[0, 1]), residuals(obs[0, 0], solar, atmospheric, reactor),
                      np.array([1-gate[0], 2-model[0, 2], 1 if valid[0] else -1]), model[0])
    return cache[key]


def check_point(unit, width, equality_mass=False):
    mass, _, margins, model = evaluate(unit)
    ind = audit["observe"](model[None, :], left, 1, group["operator"], 0.)
    ind.update(audit["forward_gate_and_determinant"](model, left, 1, group["operator"], group["signs"], 0.))
    angle_residuals = residuals(ind["delta_from_j_and_moduli_deg"], *ind["mixing_angles"])
    mass_pass = abs(ind["mee_meV"]-3) <= 1e-9 if equality_mass else True
    require = width if width > 0 else 1e-7
    return {"unit": unit.tolist(), "mass_meV": ind["mee_meV"], "width": width,
            "gate": ind["independent_gate"], "mixing_angles": ind["mixing_angles"],
            "scaled_angle_residuals": angle_residuals.tolist(), "split_ratio": float(model[5]),
            "heavy_ratio": float(model[2]), "independent_mass_difference_meV": ind["mee_meV"]-mass,
            "verified": bool(mass_pass and abs(ind["mee_meV"]-mass) < 1e-9 and
                             ind["independent_gate"] <= 1 and model[2] <= 2 and
                             .029 <= model[5] <= .0308 and margins[2] > 0 and
                             max(abs(angle_residuals)) <= require)}


def record(result, width, equal_mass=False):
    return check_point(result.x[:7], width, equal_mass) | {"success": bool(result.success),
                    "message": str(result.message), "iterations": int(result.nit)}


def main():
    current = np.array(anchor["unit"])
    bounds = [(0., 1.)]*7
    options = {"maxiter": 180, "ftol": 1e-12}
    ladder = []
    for width in (1., .75, .5, .25, 0.):
        physics = {"type": "ineq", "fun": lambda x: evaluate(x)[2]-1e-8}
        if width:
            angle = {"type": "ineq", "fun": lambda x: np.r_[width-evaluate(x)[1], width+evaluate(x)[1]]-1e-8}
        else:
            angle = {"type": "eq", "fun": lambda x: evaluate(x)[1]}
        result = minimize(lambda x: -evaluate(x)[0], current, method="SLSQP",
                          bounds=bounds, constraints=[physics, angle], options=options)
        ladder.append(record(result, width))
        current = result.x
    expansions = []
    for name, start in [("232", np.array(anchor["unit"])), ("ladder-1", np.array(ladder[0]["unit"]))]:
        def combined(v):
            _, angles, margins, _ = evaluate(v[:7])
            return np.r_[margins, v[7]-angles, v[7]+angles]-1e-8
        result = minimize(lambda v: v[7], np.r_[start, 1.], method="SLSQP",
                          bounds=bounds+[(0., 4.)], options=options, constraints=[
                              {"type": "ineq", "fun": combined},
                              {"type": "eq", "fun": lambda v: (evaluate(v[:7])[0]-3.)/.001}])
        expansions.append(record(result, float(result.x[7]), True) | {"start": name})
    print(json.dumps({"ladder": ladder, "expansions": expansions}, indent=2))


if __name__ == "__main__":
    main()
