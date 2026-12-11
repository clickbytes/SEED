"""Replay baseline and expanded alignment-120 boxes with a physical forward evaluator."""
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
OPERATORS = runpy.run_path(str(ROOT / "2026-12-10-iter185" / "profiled_policy.py"))["representatives"]()


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


MIDPOINT = read(221, "output-midpoint.txt")
TARGET = np.r_[MIDPOINT["target"], MIDPOINT["derived_solar"]]
TOL = np.r_[MIDPOINT["tolerance"], MIDPOINT["derived_solar_tolerance"]]


def domain(expand):
    low, high = Q["LOW"].copy(), Q["HIGH"].copy()
    if expand:
        width = (high[:2]-low[:2])/2
        low[:2] -= width
        high[:2] += width
    return low, high, .12 if expand else .13


def evaluator(signs, operator, bounds):
    left = INV["up_rotation"](signs)
    low, high, z_floor = bounds

    def evaluate(unit):
        condition = low + unit*(high-low)
        roots, real = Q["roots"](condition, left, 1, operator)
        z = roots[:, 1]
        # A harmless placeholder is used only for rows without a finite positive
        # root. Valid rows are always reconstructed with their raw z.
        use_z = np.where(real & np.isfinite(z) & (z > 0) & (z < 1), z, .20)
        inputs = condition.copy()
        inputs[:, 4] = use_z
        model, mix_ok, geometry_ok = INV["reconstruct"](inputs, left, 1)
        forward = INV["SHARED"]["evaluate"](model, 1, left, operator)
        matching = np.abs(forward[:, 9]-condition[:, 4])
        passable = real & geometry_ok & (z >= z_floor) & (z <= .42)
        assert np.max(matching[passable], initial=0) < 1e-9
        gate = INV["CHECK"]["joint"](forward)
        lepton = Q["LEPTON"]["held_out"](model, left, 1, operator)
        obs = np.c_[lepton[:, :2], forward[:, 11:13], forward[:, 10]]
        residual = (obs-TARGET)/TOL
        feasible = passable & mix_ok & (gate <= 1)
        joint = feasible & (np.max(np.abs(residual), axis=1) <= 1)
        out_ckm = np.any((condition[:, :2] < Q["LOW"][:2]) |
                         (condition[:, :2] > Q["HIGH"][:2]), axis=1)
        return {"conditioned": condition, "roots_z": z, "model": model, "gate": gate,
                "obs": obs, "residual": residual, "matching": matching, "feasible": feasible,
                "joint": joint, "passable": passable, "outside_original_ckm": out_ckm,
                "below_original_z": z < .13}

    return evaluate


def reconstruct(row, index, signs, op):
    physical = row["model"][index]
    left = INV["up_rotation"](signs)
    mass_phase = AUDIT["observe"](physical[None], left, 1, op)
    audited = AUDIT["forward_gate_and_determinant"](physical, left, 1, op, signs)
    solar, atmosphere, reactor = audited["mixing_angles"]
    obs = [mass_phase["delta_from_j_and_moduli_deg"], mass_phase["mee_meV"], atmosphere, reactor, solar]
    np.testing.assert_allclose(obs, row["obs"][index], atol=1e-8, rtol=0)
    np.testing.assert_allclose(audited["independent_gate"], row["gate"][index], atol=1e-8, rtol=0)
    np.testing.assert_allclose(audited["charged_ratio"], row["conditioned"][index, 4], atol=1e-9, rtol=0)
    return {"signs": signs, "operator": op, "conditioned": row["conditioned"][index].tolist(),
            "physical": physical.tolist(), "gate": audited["independent_gate"], "observables": obs,
            "largest_normalized_residual": float(np.max(np.abs((obs-TARGET)/TOL))),
            "outside_original_ckm": bool(row["outside_original_ckm"][index]),
            "below_original_z": bool(row["below_original_z"][index]), "joint_verified": bool(row["joint"][index])}


def local_minimize(bounds, signs, op, conditioned):
    low, high, floor = bounds
    evaluator_here = evaluator(signs, op, bounds)
    start = (np.array(conditioned)-low)/(high-low)

    @lru_cache(maxsize=16384)
    def check(unit):
        return evaluator_here(np.array([unit]))

    def z_value(unit):
        return check(tuple(unit))["model"][0, 1]

    def constraints(unit):
        row = check(tuple(unit))
        z = row["model"][0, 1]
        residual = row["residual"][0]
        buff = 1e-8
        return np.r_[1-buff-residual, 1-buff+residual, 1-buff-row["gate"][0],
                     2-buff-row["model"][0, 2], z-floor, .42-z,
                     1 if row["matching"][0] < 1e-9 else -1]

    checked_start = check(tuple(start))
    assert checked_start["joint"][0]
    result = minimize(z_value, start, method="SLSQP", bounds=[(0, 1)]*7,
                      constraints=[{"type": "ineq", "fun": constraints}],
                      options={"maxiter": 120, "ftol": 1e-11})
    row = check(tuple(result.x))
    output = {"start_z": float(checked_start["model"][0, 1]), "solver_success": bool(result.success),
              "message": str(result.message), "evaluations": result.nfev, "end_z": float(row["model"][0, 1]),
              "end_joint_verified": bool(row["joint"][0])}
    if row["passable"][0]:
        output["reconstructed"] = reconstruct(row, 0, signs, op)
    return output


def run(expand, starts, uniform, noise):
    bounds = domain(expand)
    low, high, _ = bounds
    conditioned = np.array([start[2] for start in starts])
    start_units = (conditioned-low)/(high-low)
    local = np.clip(start_units[np.arange(len(noise)) % len(start_units)]+noise, 0, 1)
    points = np.vstack((uniform, local, start_units))
    rows = []
    for op, signs in product((tuple(op) for op in OPERATORS if op[0] != op[1]),
                              product((1, -1), repeat=2)):
        values = evaluator(signs, op, bounds)(points)
        random = np.arange(len(points)) < len(uniform)+len(noise)
        outside = values["outside_original_ckm"] | values["below_original_z"]
        counts = {"geometric_draws": int(np.count_nonzero(random & values["passable"])),
                  "gate_draws": int(np.count_nonzero(random & values["feasible"])),
                  "joint_draws": int(np.count_nonzero(random & values["joint"])),
                  "new_region_geometric_draws": int(np.count_nonzero(random & outside & values["passable"])),
                  "new_region_gate_draws": int(np.count_nonzero(random & outside & values["feasible"])),
                  "new_region_joint_draws": int(np.count_nonzero(random & outside & values["joint"])),
                  "low_z_geometric_draws": int(np.count_nonzero(random & values["below_original_z"] & values["passable"])),
                  "wide_ckm_geometric_draws": int(np.count_nonzero(random & values["outside_original_ckm"] & values["passable"])),
                  "anchor_joint_count": int(np.count_nonzero((~random) & values["joint"]))}
        hits = [reconstruct(values, i, signs, op) for i in np.flatnonzero(values["joint"])]
        z_geometric = values["roots_z"][random & values["passable"]]
        rows.append({"operator": op, "signs": signs, "counts": counts, "hits": hits,
                     "smallest_geometric_z": float(z_geometric.min()) if len(z_geometric) else None})
    assert len(rows) == 108
    return {"expanded": expand, "z_floor": bounds[2], "scan_draws": len(rows)*(len(uniform)+len(noise)),
            "summary": {key: sum(row["counts"][key] for row in rows) for key in rows[0]["counts"]},
            "strata": rows, "local_minima": [local_minimize(bounds, signs, op, anchor)
                                             for signs, op, anchor in starts]}


def main():
    paired_signs = read(241, "output-signs.json")["starts"]
    op = (3, 4.5, 1/6)
    starts = [(row["signs"], op, (Q["LOW"]+np.array(group["unit"])*(Q["HIGH"]-Q["LOW"])).tolist())
              for group in paired_signs for row in group["variants"] if row["joint"]]
    assert len(starts) == 4
    rng = np.random.default_rng(25101)
    uniform, jitters = rng.random((1024, 7)), rng.normal(0, .06, (1024, 7))
    results = [run(expand, starts, uniform, jitters) for expand in (False, True)]
    destination = HERE / "output-expanded.json"
    destination.write_text(json.dumps({"runs": results}, indent=2)+"\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
