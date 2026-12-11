"""Profile the constrained maximum m_bb at the registered iter221 angles."""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
CAT209 = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())
DATA219 = json.loads((ROOT / "2026-12-11-iter219" / "results.json").read_text())
DATA221 = json.loads((ROOT / "2026-12-11-iter221" / "output-midpoint.txt").read_text())
DATA223 = json.loads((ROOT / "2026-12-11-iter223" / "output-handoff.txt").read_text())

OPERATOR = [3, 4.5, 1 / 6]
TARGETS = np.array([105., .447, .02270457184752106, .31332764764391396])
TOLS = np.array([.1, .0001, .00001, .0001])
SIZE, GENERATIONS = 80, 240
SEEDS = (22401, 22402)
RNU_BOUNDS = (.0290, .0308)
HEAVY_RATIO_MAX = 2.0


def anchors():
    out = []
    for alignment in ("102", "120"):
        row = next(r for r in DATA219["alignments"] if r["alignment"] == alignment)
        out.append({"alignment": alignment, "signs": [-1, 1], "root": 1, "mirror": 1,
                    "id": f"iter219-best-{alignment}",
                    "unit": row["best"]["unit_coordinates"]})
    row102 = next(r for r in DATA221["witnesses"] if r["alignment"] == "102")
    out.append({"alignment": "102", "signs": [-1, 1], "root": 1, "mirror": 1,
                "id": "iter221-102-positive-control", "unit": row102["unit"]})
    for hit in DATA223["hits"]:
        if hit["operator"] != OPERATOR or hit["alignment"] != "120":
            continue
        common = {"alignment": "120", "signs": hit["signs"], "root": hit["root"],
                  "mirror": hit["mirror"]}
        out.append(common | {"id": f"iter223-hit-draw{hit['draw']}-signs{hit['signs']}",
                             "unit": hit["unit"]})
        out.append(common | {"id": f"iter223-midpoint-draw{hit['draw']}-signs{hit['signs']}",
                             "unit": hit["midpoint"]["unit"]})
    return out


def run_anchor(start, seed):
    group = {k: start[k] for k in ("alignment", "signs", "root", "mirror")}
    group["operator"] = OPERATOR
    alignment = int(start["alignment"] == "120")
    left = CHECK["INVERSE"]["up_rotation"](start["signs"])
    rng = np.random.default_rng(seed)
    population = rng.random((SIZE, 7))
    anchor = np.asarray(start["unit"], dtype=float)
    population[0] = anchor
    population[1:12] = np.clip(anchor + rng.normal(0, .06, (11, 7)), 0, 1)

    def evaluate(points):
        rank, gate, model, lepton, valid = CHECK["evaluate"](
            points, left, group, group["root"], 0, np.zeros(len(points)))
        scored = CHECK["INVERSE"]["SHARED"]["evaluate"](
            model, alignment, left, OPERATOR, np.zeros(len(points)))
        # Shared output columns: angles 10=solar, 11=atmospheric, 12=reactor.
        angles = scored[:, 10:13]
        residuals = np.column_stack((lepton[:, 0] - TARGETS[0],
                                     angles[:, 1] - TARGETS[1],
                                     angles[:, 2] - TARGETS[2],
                                     angles[:, 0] - TARGETS[3])) / TOLS
        max_residual = np.max(np.abs(residuals), axis=1)
        r, rnu = model[:, 2], model[:, 5]
        bounds_ok = (r <= HEAVY_RATIO_MAX + 1e-12) & (rnu >= RNU_BOUNDS[0] - 1e-12) & (rnu <= RNU_BOUNDS[1] + 1e-12)
        feasible = valid & (gate <= 1) & bounds_ok & (max_residual <= 1)
        violation = np.maximum.reduce((max_residual, gate, np.maximum(0, r - HEAVY_RATIO_MAX) / 1e-6,
                                       np.maximum(0, RNU_BOUNDS[0] - rnu) / 1e-8,
                                       np.maximum(0, rnu - RNU_BOUNDS[1]) / 1e-8))
        objective = np.where(feasible, -lepton[:, 1], 1000 + violation)
        return objective, rank, gate, model, lepton, angles, residuals, valid, feasible

    objective = evaluate(population)[0]
    for _ in range(GENERATIONS):
        order = rng.permutation(SIZE)
        position = order.argsort()[:, None]
        a, b, c = population[order[(position + rng.choice(np.arange(1, SIZE), 3, replace=False)) % SIZE]].transpose(1, 0, 2)
        mutant = np.clip(a + .70 * (b - c), 0, 1)
        cross = rng.random(population.shape) < .85
        cross[np.arange(SIZE), rng.integers(7, size=SIZE)] = True
        trial = np.where(cross, mutant, population)
        new = evaluate(trial)[0]
        better = new <= objective
        population[better], objective[better] = trial[better], new[better]

    i = int(objective.argmin())
    point = population[i:i+1]
    _, rank, gate, model, lepton, angles, residuals, valid, feasible = evaluate(point)
    physical = model[0]
    independent = AUDIT["observe"](model, left, alignment, OPERATOR, 0.)
    independent.update(AUDIT["forward_gate_and_determinant"](
        physical, left, alignment, OPERATOR, start["signs"], 0.))
    e17 = (angles[0, 0] * angles[0, 1] + (1 - angles[0, 0]) * (1 - angles[0, 1]) * angles[0, 2]
           - 2 * np.sqrt(angles[0, 0] * (1 - angles[0, 0]) * angles[0, 1]
                        * (1 - angles[0, 1]) * angles[0, 2]) * np.cos(np.deg2rad(lepton[0, 0])))
    m3_mev = np.sqrt(2.514e-3) * 1000
    amplitude_2 = m3_mev * np.sqrt(physical[5]) * angles[0, 0] * (1 - angles[0, 2])
    amplitude_3 = m3_mev * angles[0, 2]
    phase_cosine = (lepton[0, 1]**2 - amplitude_2**2 - amplitude_3**2) / (2 * amplitude_2 * amplitude_3)
    folded_phase = (float(np.degrees(np.arccos(np.clip(phase_cosine, -1, 1))))
                    if -1 - 1e-10 <= phase_cosine <= 1 + 1e-10 else None)
    return {"anchor_id": start["id"], "seed": seed, "alignment": start["alignment"],
            "signs": start["signs"], "root": start["root"], "mirror": start["mirror"],
            "unit_coordinates": point[0].tolist(), "physical_inputs": physical.tolist(),
            "rank": float(rank[0]), "gate": float(gate[0]), "valid": bool(valid[0]),
            "feasible": bool(feasible[0]), "delta_deg": float(lepton[0, 0]),
            "m_bb_meV": float(lepton[0, 1]), "angles_sin2": angles[0].tolist(),
            "folded_majorana_relative_phase_deg": folded_phase,
            "scaled_residuals": (residuals[0]).tolist(),
            "max_abs_scaled_target_residual": float(np.max(np.abs(residuals[0]))),
            "r_heavy": float(physical[2]), "heavy_bound_slack": float(HEAVY_RATIO_MAX - physical[2]),
            "rnu": float(physical[5]), "rnu_lower_slack": float(physical[5] - RNU_BOUNDS[0]),
            "rnu_upper_slack": float(RNU_BOUNDS[1] - physical[5]),
            "e17_value": float(e17), "e17_residual": float(e17 - 1/6),
            "independent": independent}


def main():
    starts = anchors()
    trials = [run_anchor(start, seed) for start in starts for seed in SEEDS]
    grouped = []
    for start in starts:
        rows = [r for r in trials if r["anchor_id"] == start["id"]]
        feasible = [r for r in rows if r["feasible"]]
        grouped.append({"anchor_id": start["id"], "alignment": start["alignment"],
                        "signs": start["signs"], "coverage_seeds": SEEDS,
                        "feasible_runs": len(feasible),
                        "attained_max": max(feasible, key=lambda row: row["m_bb_meV"]) if feasible else None,
                        "trials": rows})
    control = [r for r in trials if r["alignment"] == "102" and r["feasible"]]
    assert control, "102 positive control failed; invalidate this profile run"
    # Verify all candidates labeled feasible with the independent reconstruction.
    for row in trials:
        if row["feasible"]:
            indep = row["independent"]
            np.testing.assert_allclose([indep["independent_gate"], indep["mee_meV"],
                                        indep["delta_from_j_and_moduli_deg"],
                                        indep["mixing_angles"][1], indep["mixing_angles"][2]],
                                       [row["gate"], row["m_bb_meV"], row["delta_deg"],
                                        row["angles_sin2"][1], row["angles_sin2"][2]],
                                       rtol=0, atol=1e-8)
            assert abs(row["e17_residual"]) < 1e-8
    output = {"protocol": {"iteration": 224, "operator": OPERATOR, "mirror": 1, "root": 1,
               "eta_deg": 0, "targets_order": ["delta_deg", "sin2_theta23", "sin2_theta13", "sin2_theta12_E17"],
               "targets": TARGETS.tolist(), "tolerances": TOLS.tolist(),
               "original_gate_max": 1, "rnu_bounds": RNU_BOUNDS, "heavy_ratio_max": HEAVY_RATIO_MAX,
               "population": SIZE, "generations": GENERATIONS, "seeds_per_anchor": SEEDS,
               "objective": "lexicographic: satisfy gate/angle targets and bounds, then maximize m_bb",
               "note": "m_bb=3.000 meV is not imposed; failed anchors are misses, not infeasibility proofs"},
               "anchors": [{k: s[k] for k in ("id", "alignment", "signs", "root", "mirror", "unit")} for s in starts],
               "groups": grouped, "trials": trials}
    feasible = [r for r in trials if r["feasible"]]
    for alignment in ("102", "120"):
        values = [r["m_bb_meV"] for r in feasible if r["alignment"] == alignment]
        output[f"pooled_attained_max_{alignment}"] = max(values) if values else None
    dest = HERE / "results.json"
    dest.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(dest), "anchor_count": len(starts),
                      "run_count": len(trials), "feasible_run_count": len(feasible),
                      "pooled_attained_max_102": output["pooled_attained_max_102"],
                      "pooled_attained_max_120": output["pooled_attained_max_120"],
                      "anchors": [{"id": g["anchor_id"], "alignment": g["alignment"],
                                   "signs": g["signs"], "feasible_runs": g["feasible_runs"],
                                   "attained_max": g["attained_max"]["m_bb_meV"] if g["attained_max"] else None,
                                   "best_gate": min(r["gate"] for r in g["trials"]),
                                   "best_target_residual": min(r["max_abs_scaled_target_residual"] for r in g["trials"])}
                                  for g in grouped]}, indent=2))


if __name__ == "__main__":
    main()
