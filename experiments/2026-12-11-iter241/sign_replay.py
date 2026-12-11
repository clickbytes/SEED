"""Replay unchanged conditioned inputs under all four quark signs."""
from itertools import combinations, product
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS = runpy.run_path(str(ROOT / "2026-12-11-iter221" / "e17_midpoint.py"))
Q = CHECKS["TOOLS"]["CHECK"]
INV = Q["INVERSE"]
AUDIT = CHECKS["TOOLS"]["AUDIT"]
OPERATOR = (3, 4.5, 1/6)


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def witness(unit, signs, target, tolerance):
    points = np.array([unit])
    conditioned = Q["LOW"] + points*(Q["HIGH"]-Q["LOW"])
    left = INV["up_rotation"](signs)
    group = {"alignment": "120", "operator": OPERATOR, "mirror": 1}
    roots, root_real = Q["roots"](conditioned, left, 1, OPERATOR)
    _, gate, model, lepton, allowed = Q["evaluate"](points, left, group, 1, 0)
    forward = INV["SHARED"]["evaluate"](model, 1, left, OPERATOR)
    obs = np.r_[lepton[0, :2], forward[0, 11:13], forward[0, 10]]
    verified = bool(allowed[0] and gate[0] <= 1 and model[0, 2] <= 2)
    q_mismatch = float(forward[0, 9] - conditioned[0, 4])
    if verified:
        physics = AUDIT["forward_gate_and_determinant"](model[0], left, 1, OPERATOR, signs)
        independent = AUDIT["observe"](model, left, 1, OPERATOR)
        solar, atmosphere, reactor = physics["mixing_angles"]
        np.testing.assert_allclose(obs, [independent["delta_from_j_and_moduli_deg"],
                                         independent["mee_meV"], atmosphere, reactor, solar],
                                   atol=1e-8, rtol=0)
        assert abs(physics["independent_gate"]-gate[0]) < 1e-8 and abs(q_mismatch) < 1e-10
    scaled = (obs-target)/tolerance
    return {"signs": signs, "root_real": bool(root_real[0]), "allowed": bool(allowed[0]),
            "gate": float(gate[0]), "raw_z": float(roots[0, 1]), "mixing": float(model[0, 2]),
            "ratio": float(model[0, 5]), "unit_box": bool(np.all((points>=0)&(points<=1))),
            "q_forward_minus_input": q_mismatch, "mass_phase_mismatch_rad": 0.0, "obs": obs.tolist(),
            "scaled_residuals": scaled.tolist(), "verified": verified,
            "joint": bool(verified and np.max(np.abs(scaled)) <= 1)}


def main():
    midpoint = read(221, "output-midpoint.txt")
    target = np.r_[midpoint["target"], midpoint["derived_solar"]]
    tolerances = np.r_[midpoint["tolerance"], midpoint["derived_solar_tolerance"]]
    saved_223 = read(223, "output-handoff.txt")["hits"]
    assert saved_223[0]["unit"] == saved_223[1]["unit"]
    best_232 = read(232, "output-refinement.txt")["best"]
    best_235 = read(235, "output-interior.txt")["best"]
    balanced_235 = read(235, "output-balanced.txt")["best"]
    all_pairs = []
    starts = []
    for label, unit in [("223 common", saved_223[0]["unit"]), ("232 best", best_232["unit"]),
                        ("235 best", best_235["unit"]), ("235 balanced", balanced_235["unit"])]:
        rows = [witness(unit, signs, target, tolerances) for signs in product((1, -1), repeat=2)]
        for a, b in combinations(rows, 2):
            delta = np.asarray(b["obs"])-a["obs"]
            delta[0] = (delta[0]+180)%360-180
            exceeds = bool(np.any(np.abs(delta) > [1e-7, 1e-7, 1e-9, 1e-9, 1e-9]))
            all_pairs.append({"start": label, "signs": [a["signs"], b["signs"]],
                              "b_minus_a_obs": delta.tolist(), "b_minus_a_gate": b["gate"]-a["gate"],
                              "both_admitted": a["verified"] and b["verified"],
                              "counterexample_to_coordinatewise_equivalence":
                              a["verified"] and b["verified"] and exceeds})
        starts.append({"start": label, "unit": unit, "variants": rows})
    output = HERE / "output-signs.json"
    output.write_text(json.dumps({"order": ["delta_deg", "mass_meV", "sin2_atmospheric", "sin2_reactor", "sin2_solar"],
                                  "starts": starts, "pairs": all_pairs}, indent=2)+"\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
