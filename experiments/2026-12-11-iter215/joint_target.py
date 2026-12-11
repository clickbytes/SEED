"""Probe simultaneous m_bb=3 meV and delta=105 deg at eta=0 (iter215)."""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
CAT209 = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())
OPERATOR = [3, 4.5, 1 / 6]
TARGET_MEE = 3.000
TARGET_DELTA = 105.0
MEE_TOL = 0.001
DELTA_TOL = 0.1
POPULATION = 80
GENERATIONS = 300
SEEDS = (21501, 21502, 21503)


def score(points, left, group):
    # Iter209 fixes eta=0, root=1 and uses the original joint gate.
    rank, gate, model, lepton, valid = CHECK["evaluate"](
        points, left, group, group["root"], 0, np.zeros(len(points)))
    dres = (lepton[:, 0] - TARGET_DELTA) / DELTA_TOL
    mres = (lepton[:, 1] - TARGET_MEE) / MEE_TOL
    target_loss = np.maximum(abs(dres), abs(mres))
    feasible = valid & (gate <= 1)
    loss = np.where(feasible, target_loss, 1e6 + np.minimum(gate, 1e5))
    return loss, gate, model, lepton, valid, dres, mres


def optimize(group, seed, anchors):
    left = CHECK["INVERSE"]["up_rotation"](group["signs"])
    rng = np.random.default_rng(seed)
    population = rng.random((POPULATION, 7))
    population[0] = anchors[0]
    n = min(len(anchors), POPULATION - 1)
    population[1:n + 1] = anchors[:n]
    population[n + 1:n + 12] = np.clip(anchors[0] + rng.normal(0, .06, (min(11, POPULATION-n-1), 7)), 0, 1)
    loss = score(population, left, group)[0]
    for _ in range(GENERATIONS):
        order = rng.permutation(POPULATION)
        position = order.argsort()[:, None]
        offsets = rng.choice(np.arange(1, POPULATION), 3, replace=False)
        a, b, c = population[order[(position + offsets) % POPULATION]].transpose(1, 0, 2)
        mutant = np.clip(a + .70 * (b - c), 0, 1)
        crossover = rng.random(population.shape) < .85
        crossover[np.arange(POPULATION), rng.integers(7, size=POPULATION)] = True
        trial = np.where(crossover, mutant, population)
        new_loss = score(trial, left, group)[0]
        better = new_loss <= loss
        population[better], loss[better] = trial[better], new_loss[better]
    values = score(population, left, group)
    index = int(values[0].argmin())
    _, gate, model, lepton, valid, dres, mres = (value[index] for value in values)
    point = population[index]
    return {
        "seed": seed, "unit_coordinates": point.tolist(), "physical_inputs": model.tolist(),
        "gate": float(gate), "valid": bool(valid), "feasible": bool(valid and gate <= 1),
        "delta_deg": float(lepton[0]), "mee_meV": float(lepton[1]),
        "scaled_delta_residual": float(dres), "scaled_mee_residual": float(mres),
        "scaled_max_residual": float(max(abs(dres), abs(mres))),
        "loss": float(values[0][index]),
    }


def audit(group, fit):
    left = CHECK["INVERSE"]["up_rotation"](group["signs"])
    model = np.asarray([fit["physical_inputs"]])
    alignment = int(group["alignment"] == "120")
    independent = AUDIT["observe"](model, left, alignment, OPERATOR, 0.0)
    independent.update(AUDIT["forward_gate_and_determinant"](
        model[0], left, alignment, OPERATOR, group["signs"], 0.0))
    independent["scaled_delta_residual"] = (independent["delta_from_j_and_moduli_deg"] - TARGET_DELTA) / DELTA_TOL
    independent["scaled_mee_residual"] = (independent["mee_meV"] - TARGET_MEE) / MEE_TOL
    independent["scaled_max_residual"] = max(abs(independent["scaled_delta_residual"]),
                                               abs(independent["scaled_mee_residual"]))
    return independent


def main():
    rows = []
    for alignment in ("102", "120"):
        source = next(row for row in CAT209["refined"]
                      if row["operator"] == OPERATOR and row["alignment"] == alignment)
        fits = sorted((fit for fit in source["fits"] if fit["rank"] <= 1), key=lambda fit: fit["rank"])
        anchors = [np.asarray(fit["unit"], dtype=float) for fit in fits]
        trials = [optimize(source, seed, anchors) for seed in SEEDS]
        feasible = [fit for fit in trials if fit["feasible"]]
        best = min(feasible or trials, key=lambda fit: fit["scaled_max_residual"])
        independent = audit(source, best)
        row = {
            "alignment": alignment, "operator": OPERATOR,
            "signs": source["signs"], "mirror": source["mirror"], "root": source["root"],
            "eta_deg": 0.0, "target_delta_deg": TARGET_DELTA, "target_mee_meV": TARGET_MEE,
            "tolerances": {"delta_deg": DELTA_TOL, "mee_meV": MEE_TOL},
            "best": best, "all_trials": trials, "independent_forward": independent,
        }
        assert abs(independent["independent_gate"] - best["gate"]) < 1e-8
        assert abs(independent["delta_from_j_and_moduli_deg"] - best["delta_deg"]) < 1e-7
        assert abs(independent["mee_meV"] - best["mee_meV"]) < 1e-7
        assert abs(independent["jq_quartet_12"] - independent["jq_quartet_23"]) < 1e-14
        assert independent["unitarity_max"] < 1e-12 and independent["takagi_offdiag_max"] < 1e-12
        assert abs(independent["det_total_argument_after_branch_sign_deg"]) < 1e-8
        rows.append(row)
    both_match = all(row["best"]["feasible"] and
                     abs(row["best"]["delta_deg"] - TARGET_DELTA) <= DELTA_TOL and
                     abs(row["best"]["mee_meV"] - TARGET_MEE) <= MEE_TOL for row in rows)
    output = {"protocol": {"iteration": 215, "eta_deg": 0.0,
                           "joint_targets": {"delta_deg": TARGET_DELTA, "mee_meV": TARGET_MEE},
                           "scaled_loss": "max(abs(delta-105)/0.1 deg, abs(mee-3)/0.001 meV)",
                           "gate": "iter206 original joint gate <= 1",
                           "population": POPULATION, "generations": GENERATIONS,
                           "seeds": SEEDS},
              "both_alignments_numerically_reproduced": both_match,
              "alignments": rows}
    (HERE / "results.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"both_alignments_numerically_reproduced": both_match,
                      "summary": [{"alignment": row["alignment"], "feasible": row["best"]["feasible"],
                                   "gate": row["best"]["gate"], "delta_deg": row["best"]["delta_deg"],
                                   "mee_meV": row["best"]["mee_meV"],
                                   "scaled_delta_residual": row["best"]["scaled_delta_residual"],
                                   "scaled_mee_residual": row["best"]["scaled_mee_residual"],
                                   "scaled_max_residual": row["best"]["scaled_max_residual"]}
                                  for row in rows]}, indent=2))


if __name__ == "__main__":
    main()
