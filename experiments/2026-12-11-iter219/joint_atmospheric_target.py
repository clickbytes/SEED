"""Probe the iter215 twins with an additional atmospheric-angle target."""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
START215 = json.loads((ROOT / "2026-12-11-iter215" / "results.json").read_text())
OPERATOR = [3, 4.5, 1 / 6]
TARGETS = {"delta_deg": 105.0, "mee_meV": 3.000, "sin2_theta23": 0.447}
TOLERANCES = {"delta_deg": 0.1, "mee_meV": 0.001, "sin2_theta23": 0.0001}
POPULATION, GENERATIONS = 80, 300
SEEDS = (21901, 21902, 21903)


def score(points, left, group):
    rank, gate, model, lepton, valid = CHECK["evaluate"](
        points, left, group, group["root"], 0, np.zeros(len(points)))
    scored = CHECK["INVERSE"]["SHARED"]["evaluate"](
        model, int(group["alignment"] == "120"), left, OPERATOR)
    atmospheric = scored[:, 11]
    residuals = np.column_stack(((lepton[:, 0] - TARGETS["delta_deg"]) / TOLERANCES["delta_deg"],
                                 (lepton[:, 1] - TARGETS["mee_meV"]) / TOLERANCES["mee_meV"],
                                 (atmospheric - TARGETS["sin2_theta23"]) / TOLERANCES["sin2_theta23"]))
    loss = np.max(np.abs(residuals), axis=1)
    feasible = valid & (gate <= 1)
    objective = np.where(feasible, loss, 1e6 + np.minimum(gate, 1e5))
    return objective, gate, model, lepton, atmospheric, residuals, valid


def optimize(group, anchor, seed):
    left = CHECK["INVERSE"]["up_rotation"](group["signs"])
    rng = np.random.default_rng(seed)
    population = rng.random((POPULATION, 7))
    population[0] = anchor
    population[1:12] = np.clip(anchor + rng.normal(0, .06, (11, 7)), 0, 1)
    objective = score(population, left, group)[0]
    for _ in range(GENERATIONS):
        order = rng.permutation(POPULATION)
        position = order.argsort()[:, None]
        offsets = rng.choice(np.arange(1, POPULATION), 3, replace=False)
        a, b, c = population[order[(position + offsets) % POPULATION]].transpose(1, 0, 2)
        mutant = np.clip(a + .70 * (b - c), 0, 1)
        crossover = rng.random(population.shape) < .85
        crossover[np.arange(POPULATION), rng.integers(7, size=POPULATION)] = True
        trial = np.where(crossover, mutant, population)
        new_objective = score(trial, left, group)[0]
        better = new_objective <= objective
        population[better], objective[better] = trial[better], new_objective[better]
    values = score(population, left, group)
    index = int(values[0].argmin())
    _, gate, model, lepton, atmospheric, residuals, valid = (value[index] for value in values)
    offsets = {"delta_deg": float(lepton[0] - TARGETS["delta_deg"]),
               "mee_meV": float(lepton[1] - TARGETS["mee_meV"]),
               "sin2_theta23": float(atmospheric - TARGETS["sin2_theta23"])}
    passes = bool(valid and gate <= 1 and
                  abs(offsets["delta_deg"]) <= TOLERANCES["delta_deg"] and
                  abs(offsets["mee_meV"]) <= TOLERANCES["mee_meV"] and
                  abs(offsets["sin2_theta23"]) <= TOLERANCES["sin2_theta23"])
    return {"seed": seed, "unit_coordinates": population[index].tolist(),
            "physical_inputs": model.tolist(), "valid": bool(valid), "gate": float(gate),
            "delta_deg": float(lepton[0]), "mee_meV": float(lepton[1]),
            "sin2_theta23": float(atmospheric), "offsets": offsets,
            "scaled_residuals": {"delta_deg": float(residuals[0]),
                                 "mee_meV": float(residuals[1]),
                                 "sin2_theta23": float(residuals[2])},
            "max_scaled_residual": float(values[0][index]), "passes": passes}


def independent(group, candidate):
    left = CHECK["INVERSE"]["up_rotation"](group["signs"])
    model = np.asarray([candidate["physical_inputs"]])
    alignment = int(group["alignment"] == "120")
    result = AUDIT["observe"](model, left, alignment, OPERATOR)
    result.update(AUDIT["forward_gate_and_determinant"](
        model[0], left, alignment, OPERATOR, group["signs"]))
    result["scaled_residuals"] = {
        "delta_deg": (result["delta_from_j_and_moduli_deg"] - TARGETS["delta_deg"]) / TOLERANCES["delta_deg"],
        "mee_meV": (result["mee_meV"] - TARGETS["mee_meV"]) / TOLERANCES["mee_meV"],
        "sin2_theta23": (result["mixing_angles"][1] - TARGETS["sin2_theta23"]) / TOLERANCES["sin2_theta23"],
    }
    result["max_scaled_residual"] = max(abs(value) for value in result["scaled_residuals"].values())
    return result


def main():
    results = []
    for start in START215["alignments"]:
        alignment = start["alignment"]
        source = next(row for row in json.loads(
            (ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())["refined"]
            if row["operator"] == OPERATOR and row["alignment"] == alignment)
        anchor = np.asarray(start["best"]["unit_coordinates"], dtype=float)
        trials = [optimize(source, anchor, seed) for seed in SEEDS]
        best = min(trials, key=lambda row: row["max_scaled_residual"])
        independent_result = independent(source, best)
        assert abs(independent_result["independent_gate"] - best["gate"]) < 1e-8
        assert abs(independent_result["delta_from_j_and_moduli_deg"] - best["delta_deg"]) < 1e-7
        assert abs(independent_result["mee_meV"] - best["mee_meV"]) < 1e-7
        assert abs(independent_result["mixing_angles"][1] - best["sin2_theta23"]) < 1e-10
        assert abs(independent_result["jq_quartet_12"] - independent_result["jq_quartet_23"]) < 1e-14
        assert independent_result["unitarity_max"] < 1e-12 and independent_result["takagi_offdiag_max"] < 1e-12
        assert abs(independent_result["det_total_argument_after_branch_sign_deg"]) < 1e-8
        results.append({"alignment": alignment, "operator": OPERATOR,
                        "signs": source["signs"], "mirror": source["mirror"],
                        "root": source["root"], "eta_deg": 0.0,
                        "targets": TARGETS, "tolerances": TOLERANCES,
                        "trials": trials, "best": best,
                        "independent_forward": independent_result})
    confirmed = all(row["best"]["passes"] and
                    row["independent_forward"]["max_scaled_residual"] <= 1 for row in results)
    output = {"protocol": {"iteration": 219, "population": POPULATION,
                           "generations": GENERATIONS, "seeds": SEEDS,
                           "objective": "max of three absolute scaled residuals",
                           "gate": "iter206 original joint gate <= 1"},
              "confirmed_both_alignments": confirmed, "alignments": results}
    (HERE / "results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"confirmed_both_alignments": confirmed,
                      "summary": [{"alignment": row["alignment"], "passes": row["best"]["passes"],
                                   "gate": row["best"]["gate"], "delta_deg": row["best"]["delta_deg"],
                                   "mee_meV": row["best"]["mee_meV"],
                                   "sin2_theta23": row["best"]["sin2_theta23"],
                                   "scaled_residuals": row["best"]["scaled_residuals"],
                                   "independent_scaled_residuals": row["independent_forward"]["scaled_residuals"]}
                                  for row in results]}, indent=2))


if __name__ == "__main__":
    main()
