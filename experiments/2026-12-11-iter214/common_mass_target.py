"""Seek the preregistered common m_bb target across both CSD2 alignments."""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
CAT209 = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())
TARGET_MEV = 3.000
SIZE = CHECK["SIZE"]
SEEDS = (21401, 21402)


def seek(group, root, left, half, seed, anchor):
    rng = np.random.default_rng(seed)
    points = rng.random((SIZE, 7))
    points[0] = anchor
    points[1:12] = np.clip(anchor + rng.normal(0, .06, (11, 7)), 0, 1)

    def evaluate(population):
        rank, gate, model, lepton, valid = CHECK["evaluate"](
            population, left, group, root, half, None)
        cp_matches = (lepton[:, 0] >= 180) == bool(half)
        feasible = valid & (gate <= 1) & cp_matches
        objective = np.where(feasible, np.abs(lepton[:, 1] - TARGET_MEV), 1000 + gate)
        return objective, rank, gate, model, lepton, valid, feasible

    objective = evaluate(points)[0]
    for _ in range(240):
        order = rng.permutation(SIZE)
        position = order.argsort()[:, None]
        a, b, c = points[order[(position + rng.choice(np.arange(1, SIZE), 3, replace=False)) % SIZE]].transpose(1, 0, 2)
        mutant = np.clip(a + .70 * (b - c), 0, 1)
        cross = rng.random(points.shape) < .85
        cross[np.arange(SIZE), rng.integers(7, size=SIZE)] = True
        trial = np.where(cross, mutant, points)
        new = evaluate(trial)[0]
        better = new <= objective
        points[better], objective[better] = trial[better], new[better]
    i = int(objective.argmin())
    point = points[i:i+1]
    _, rank, gate, model, lepton, valid, feasible = evaluate(point)
    physical = model[0]
    independent = AUDIT["observe"](model, left, int(group["alignment"] == "120"), group["operator"], 0.)
    independent.update(AUDIT["forward_gate_and_determinant"](
        physical, left, int(group["alignment"] == "120"), group["operator"], group["signs"], 0.))
    np.testing.assert_allclose([independent["mee_meV"], independent["independent_gate"]],
                               [lepton[0, 1], gate[0]], rtol=0, atol=1e-8)
    return {"seed": seed, "half": half, "root": root, "unit_coordinates": point[0].tolist(),
            "gate": float(gate[0]), "rank": float(rank[0]), "feasible": bool(feasible[0]),
            "delta_deg": float(lepton[0, 0]), "m_bb_meV": float(lepton[0, 1]),
            "target_residual_meV": float(abs(lepton[0, 1] - TARGET_MEV)),
            "physical_inputs": physical.tolist(), "independent_takagi": independent}


def main():
    output = {"protocol": {"fixed_target_meV": TARGET_MEV, "eta_deg": 0,
               "alignments": ["102", "120"], "cp_halves": [0, 1],
               "de_settings": {"population": SIZE, "generations": 240, "seeds": SEEDS},
               "objective": "minimize |m_bb - target| among valid gate<=1 points in requested CP half",
               "gate": "iter206 Q-conditioned original joint gate; exact eta=0",
               "starts": "best rank fit among the refined iter209 witnesses per alignment",
               "postcheck": "iter204 independent Takagi mass and reconstructed physical model gate"},
               "target_results": []}
    for alignment in ("102", "120"):
        group = next(r for r in CAT209["refined"]
                     if r["operator"] == [3, 4.5, 1/6] and r["alignment"] == alignment)
        start = min(group["fits"], key=lambda row: row["rank"])
        left = CHECK["INVERSE"]["up_rotation"](group["signs"])
        for half in (0, 1):
            fits = [seek(group, group["root"], left, half, seed, np.asarray(start["unit"]))
                    for seed in SEEDS]
            feasible = [row for row in fits if row["feasible"]]
            output["target_results"].append({"alignment": alignment, "operator": group["operator"],
                                              "signs": group["signs"], "mirror": group["mirror"],
                                              "half": half, "source_iter209_seed": start["seed"],
                                              "fits": fits,
                                              "best": min(feasible, key=lambda row: row["target_residual_meV"])
                                                      if feasible else None})
    best_residual = [r["best"]["target_residual_meV"] for r in output["target_results"] if r["best"]]
    output["all_four_halves_feasible"] = len(best_residual) == 4
    output["largest_target_residual_meV"] = max(best_residual) if best_residual else None
    destination = HERE / "common-target-results.json"
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(destination), "target_meV": TARGET_MEV,
                      "all_four_halves_feasible": output["all_four_halves_feasible"],
                      "largest_target_residual_meV": output["largest_target_residual_meV"],
                      "results": [{"alignment": r["alignment"], "half": r["half"],
                                  "gate": r["best"]["gate"] if r["best"] else None,
                                  "m_bb_meV": r["best"]["m_bb_meV"] if r["best"] else None,
                                  "residual_meV": r["best"]["target_residual_meV"] if r["best"] else None,
                                  "delta_deg": r["best"]["delta_deg"] if r["best"] else None}
                                 for r in output["target_results"]]}, indent=2))


if __name__ == "__main__":
    main()
