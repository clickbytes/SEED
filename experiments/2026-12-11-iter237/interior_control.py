"""Reproduce the exact center and stress its local 102 neighborhood."""
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS = runpy.run_path(str(ROOT / "2026-12-11-iter221" / "e17_midpoint.py"))
Q = CHECKS["TOOLS"]["CHECK"]
INV = Q["INVERSE"]
AUDIT = CHECKS["TOOLS"]["AUDIT"]
OPERATOR = (3, 4.5, 1/6)


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


MIDPOINT = read(221, "output-midpoint.txt")
TARGET = np.array(MIDPOINT["target"])
TOL = np.array(MIDPOINT["tolerance"])


def implied_solar(target):
    phase, _, atmosphere, reactor = target
    cphase = np.cos(np.deg2rad(phase))
    lo, hi = .25, .4
    for _ in range(60):
        x = (lo+hi)/2
        a = np.sqrt(x*atmosphere)
        b = np.sqrt((1-x)*(1-atmosphere)*reactor)
        if a*a+b*b-2*a*b*cphase < 1/6:
            lo = x
        else:
            hi = x
    return (lo+hi)/2


def solve(unit, label, alignment, signs, target):
    left = INV["up_rotation"](signs)
    group = {"alignment": alignment, "operator": OPERATOR, "mirror": 1, "root": 1, "signs": signs}
    index = int(alignment == "120")

    @lru_cache(maxsize=16384)
    def evaluate(unit_tuple):
        points = np.array([unit_tuple])
        _, gate, model, lepton, valid = Q["evaluate"](points, left, group, 1, 0)
        scored = INV["SHARED"]["evaluate"](model, index, left, OPERATOR)
        obs = np.r_[lepton[0, :2], scored[0, 11:13]]
        phys = model[0]
        margins = np.r_[points[0], 1-points[0], 1-gate[0], 1-phys[2]/2,
                        (phys[1]-.13)/.29, (.42-phys[1])/.29]
        return (obs-target)/TOL, margins, phys, bool(valid[0])

    def residual(x):
        return evaluate(tuple(x[:-1]))[0]

    def slack(x):
        return evaluate(tuple(x[:-1]))[1]-x[-1]

    result = minimize(lambda x: -x[-1], np.r_[unit, 0], method="SLSQP", bounds=[(0, 1)]*7+[(0, 1)],
                      constraints=[{"type": "eq", "fun": residual}, {"type": "ineq", "fun": slack}],
                      options={"maxiter": 150, "ftol": 1e-11})
    _, margins, phys, valid = evaluate(tuple(result.x[:-1]))
    lepton = AUDIT["observe"](phys[None, :], left, index, OPERATOR)
    forward = AUDIT["forward_gate_and_determinant"](phys, left, index, OPERATOR, signs)
    solar, atmosphere, reactor = forward["mixing_angles"]
    obs = np.r_[lepton["delta_from_j_and_moduli_deg"], lepton["mee_meV"], atmosphere, reactor]
    normalized = (obs-target)/TOL
    eq_max = float(np.max(np.abs(normalized)))
    solar_error = abs(solar-implied_solar(target))
    verified = bool(valid and forward["independent_gate"] <= 1 and phys[2] <= 2 and
                    .029 <= phys[5] <= .0308 and eq_max <= .01 and solar_error <= 1e-6)
    return {"case": label, "alignment": alignment, "tier": "center" if np.array_equal(TARGET, target) else "corner",
            "target": target.tolist(), "observables": obs.tolist(), "normalized_residuals": normalized.tolist(),
            "maximum_residual": eq_max, "verified": verified, "solver_success": bool(result.success),
            "solver_message": result.message, "gate": forward["independent_gate"], "mixing": float(phys[2]),
            "ratio": float(phys[5]), "z": float(phys[1]), "unit": result.x[:-1].tolist(),
            "minimum_margin": float(min(margins)), "solar_error": float(solar_error)}


def main():
    start_102 = next(row["unit"] for row in MIDPOINT["witnesses"] if row["alignment"] == "102")
    start_120 = next(row["unit"] for row in read(222, "output-boundary.txt")["witnesses"] if row["alignment"] == "120")
    row_232 = read(232, "output-refinement.txt")["best"]
    signs_232 = next(r["signs"] for r in read(224, "results.json")["trials"] if r["anchor_id"] == row_232["start"])
    center_102 = solve(start_102, "221 control", "102", [-1, 1], TARGET)
    rows = [center_102, solve(start_120, "222 boundary", "120", [-1, 1], TARGET),
            solve(row_232["unit"], "232 verified", "120", signs_232, TARGET)]
    for shifts in product((-2, 2), repeat=3):
        goal = TARGET + TOL*np.array([shifts[0], 0, shifts[1], shifts[2]])
        rows.append(solve(center_102["unit"], list(shifts), "102", [-1, 1], goal))
    dest = HERE / "output-interior.json"
    dest.write_text(json.dumps({"rows": rows}, indent=2)+"\n", encoding="utf-8")
    print(dest)


if __name__ == "__main__":
    main()
