"""Reproduce iter211's preregistered (3,9/2,1/6) m_bb profile."""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
CAT209 = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())
PRIOR207 = json.loads((ROOT / "2026-12-11-iter207" / "output-profile.txt").read_text())
SIZE = CHECK["SIZE"]
OPERATOR = [3, 4.5, 1 / 6]
SEEDS = (21101, 21102)
CAPS = (0, 2)


def get_inputs(row):
    return np.asarray(row["unit"], dtype=float)


def evaluate(points, left, group, root, half, cap):
    if cap:
        eta = np.deg2rad(cap) * (2 * points[:, 7] - 1)
        unit = points[:, :7]
    else:
        eta = None
        unit = points[:, :7]
    rank, gate, model, lepton, valid = CHECK["evaluate"](
        unit, left, group, root, half, eta)
    return rank, gate, model, lepton, valid


def optimize(group, left, root, half, cap, direction, seed, anchor):
    rng = np.random.default_rng(seed)
    anchor = np.r_[anchor, .5] if cap else np.array(anchor, dtype=float)
    population = rng.random((SIZE, len(anchor)))
    population[0] = anchor
    population[1:12] = np.clip(anchor + rng.normal(0, .06, (11, len(anchor))), 0, 1)

    def score(pop):
        rank, gate, model, lepton, valid = evaluate(pop, left, group, root, half, cap)
        if direction == 0:
            objective = rank
        else:
            # Keep a numerical margin for the independent single-point gate check.
            objective = np.where(rank <= 1 - 1e-10, direction * lepton[:, 1], 1000 + rank)
        return objective, rank, gate, model, lepton, valid

    objective = score(population)[0]
    for _ in range(240):
        order = rng.permutation(SIZE)
        position = order.argsort()[:, None]
        a, b, c = population[order[(position + rng.choice(np.arange(1, SIZE), 3, replace=False)) % SIZE]].transpose(1, 0, 2)
        donor = np.clip(a + .70 * (b - c), 0, 1)
        cross = rng.random(population.shape) < .85
        cross[np.arange(SIZE), rng.integers(len(anchor), size=SIZE)] = True
        trial = np.where(cross, donor, population)
        new = score(trial)[0]
        better = new <= objective
        population[better], objective[better] = trial[better], new[better]
    ix = int(objective.argmin())
    point = population[ix:ix+1]
    _, rank, gate, model, lepton, valid = score(point)
    eta_deg = float(cap * (2 * point[0, 7] - 1)) if cap else 0.
    row = {"seed": seed, "half": half, "cap_degrees": cap, "direction": direction,
           "unit_coordinates": point[0].tolist(), "rank": float(rank[0]), "gate": float(gate[0]),
           "delta_deg": float(lepton[0, 0]), "m_bb_meV": float(lepton[0, 1]),
           "eta_deg": eta_deg, "physical_inputs": model[0].tolist(), "valid": bool(valid[0])}
    row["feasible"] = bool(valid[0] and gate[0] <= 1 and (lepton[0, 0] >= 180) == bool(half))
    return row


def main():
    output = {"protocol": {"operator": OPERATOR, "alignments": ["102", "120"],
               "cp_halves": [0, 1], "phase_caps_degrees": [0, 2],
               "de_settings": {"population": SIZE, "generations": 240, "seeds": SEEDS},
               "gate": "iter206 condition_q original joint gate <= 1",
               "mass": "iter200 held_out on reconstructed physical_inputs only",
               "interpretation": "attained witnesses, not exhaustive profile or independent confirmation"},
               "components": []}
    for alignment in ("102", "120"):
        group = next(r for r in CAT209["refined"] if r["operator"] == OPERATOR and r["alignment"] == alignment)
        baseline = min(group["fits"], key=lambda r: r["rank"])
        root = group["root"]
        left = CHECK["INVERSE"]["up_rotation"](group["signs"])
        # Audit the retained refined witness against the underlying fixed forward model.
        pre_rank, pre_gate, pre_model, pre_lepton, pre_valid = CHECK["evaluate"](
            get_inputs(baseline)[None, :], left, group, root, int(baseline["delta"] >= 180))
        np.testing.assert_allclose([pre_gate[0], pre_lepton[0, 0], pre_lepton[0, 1]],
                                   [baseline["gate"], baseline["delta"], baseline["mee_meV"]],
                                   rtol=0, atol=1e-8)
        component = {k: group[k] for k in ("operator", "alignment", "signs", "mirror", "root")}
        component["baseline"] = baseline
        cases = []
        for cap in CAPS:
            for half in (0, 1):
                # First reach the requested CP half circle from the same best 209 witness.
                fits = [optimize(component, left, root, half, cap, 0, seed, get_inputs(baseline))
                        for seed in SEEDS]
                feasible_fits = [r for r in fits if r["feasible"]]
                case = {"half": half, "cap_degrees": cap, "half_reach": fits,
                        "mass_extrema": None}
                if feasible_fits:
                    anchor_row = min(feasible_fits, key=lambda r: r["rank"])
                    anchor = np.asarray(anchor_row["unit_coordinates"])
                    extrema = {}
                    for direction, name in ((1, "min"), (-1, "max")):
                        trials = [optimize(component, left, root, half, cap, direction,
                                           seed, anchor[:7]) for seed in SEEDS]
                        valid = [r for r in trials if r["feasible"]]
                        extrema[name] = {"trials": trials,
                                         "attained": min(valid, key=lambda r: direction * r["m_bb_meV"]) if valid else None}
                    case["mass_extrema"] = extrema
                cases.append(case)
        output["components"].append(component | {"baseline_audit": {
            "gate": float(pre_gate[0]), "delta_deg": float(pre_lepton[0, 0]),
            "m_bb_meV": float(pre_lepton[0, 1]), "valid": bool(pre_valid[0])}, "cases": cases})

    prior_values = [r["mee_meV"] for component in PRIOR207 for case in component["cases"]
                    for direction in ("min", "max") for r in [case[direction]]]
    prior_envelope = [min(prior_values), max(prior_values)]
    output["prior_iter207_envelope_meV"] = prior_envelope
    new_values = [e["attained"]["m_bb_meV"] for c in output["components"] for case in c["cases"]
                  if case["mass_extrema"] for e in case["mass_extrema"].values() if e["attained"]]
    output["new_attained_envelope_meV"] = [min(new_values), max(new_values)] if new_values else None
    output["new_outside_prior_witnesses"] = [
        {"alignment": c["alignment"], "half": case["half"], "cap_degrees": case["cap_degrees"],
         "extremum": name, "m_bb_meV": ext["attained"]["m_bb_meV"]}
        for c in output["components"] for case in c["cases"] if case["mass_extrema"]
        for name, ext in case["mass_extrema"].items() if ext["attained"]
        and not (prior_envelope[0] <= ext["attained"]["m_bb_meV"] <= prior_envelope[1])]
    prior_by_case = {}
    for alignment in ("102", "120"):
        for half in (0, 1):
            for cap in CAPS:
                values = [r["mee_meV"] for c in PRIOR207 if c["alignment"] == alignment
                          for case in c["cases"] if case["half"] == half and case["cap_degrees"] == cap
                          for r in (case["min"], case["max"])]
                prior_by_case[f"{alignment}_half{half}_cap{cap}"] = [min(values), max(values)]
    new_by_case = {}
    comparisons = {}
    for c in output["components"]:
        for case in c["cases"]:
            vals = [ext["attained"]["m_bb_meV"] for ext in (case["mass_extrema"] or {}).values()
                    if ext["attained"]]
            key = f"{c['alignment']}_half{case['half']}_cap{case['cap_degrees']}"
            new_by_case[key] = [min(vals), max(vals)] if vals else None
            old = prior_by_case[key]
            new = new_by_case[key]
            if new is not None:
                comparisons[key] = {"prior_meV": old, "new_attained_meV": new,
                                    "intervals_overlap": bool(new[0] <= old[1] and old[0] <= new[1]),
                                    "new_min_outside_old": bool(new[0] < old[0]),
                                    "new_max_outside_old": bool(new[1] > old[1])}
    output["prior_envelope_by_alignment_half_cap_meV"] = prior_by_case
    output["new_attained_by_alignment_half_cap_meV"] = new_by_case
    output["comparison_by_alignment_half_cap"] = comparisons
    destination = Path(__file__).with_name("results.json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(destination), "prior_envelope_meV": prior_envelope,
                      "new_envelope_meV": output["new_attained_envelope_meV"],
                      "outside_prior_count": len(output["new_outside_prior_witnesses"]),
                      "comparison_by_alignment_half_cap": comparisons,
                      "cases": [{"alignment": c["alignment"], "half": x["half"],
                                 "cap_degrees": x["cap_degrees"],
                                 "feasible_reach_fits": sum(r["feasible"] for r in x["half_reach"]),
                                 "best_gate": min(r["gate"] for r in x["half_reach"]),
                                 "extrema": {k: (v["attained"]["m_bb_meV"] if v["attained"] else None)
                                             for k, v in (x["mass_extrema"] or {}).items()}}
                                for c in output["components"] for x in c["cases"]]}, indent=2))


if __name__ == "__main__":
    main()
