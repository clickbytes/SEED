"""Run the preregistered fixed-eta continuation (iteration 202 / probe 241)."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
REL = runpy.run_path(str(ROOT / "experiments/2026-12-11-iter201/relative_phase.py"))
HOLDOUT = REL["HOLDOUT"]
INVERSE = REL["INVERSE"]
LOW, HIGH = INVERSE["LOW"], INVERSE["HIGH"]
SCALES = (1.0, 0.75, 0.50, 0.25, 0.0)
POP, GENERATIONS, F, CR = 80, 240, 0.70, 0.85


def objective(unit7, eta, left, alignment, mirror, operator):
    eta_unit = np.full((len(unit7), 1), (1 + eta / np.pi) / 2)
    full = np.column_stack((unit7, eta_unit))
    gate, model, scored = INVERSE["evaluate"](full[:, :7], left, alignment, mirror, operator,
                                              np.full(len(full), eta))
    extra = HOLDOUT["held_out"](model, left, alignment, operator, np.full(len(full), eta))
    inside = extra[:, 0] >= 180.0
    rank = np.where(inside, gate, 1000.0 + gate)
    heldout_gates = INVERSE["CHECK"]["residual"](scored[:, 13:])
    original_gates = abs(scored[:, 1:7])
    return rank, gate, extra, full, original_gates, heldout_gates


def continue_path(component, start, seed):
    left = INVERSE["up_rotation"](component["signs"])
    alignment = int(component["alignment"] == "120")
    mirror, operator = component["mirror"], component["operator"]
    unit8 = np.asarray(start["unit_coordinates"], dtype=float)
    eta0 = np.radians(start["eta_degrees"])
    rng = np.random.default_rng(seed)
    previous = unit8[:7].copy()
    rows = []
    for scale in SCALES:
        eta = eta0 * scale
        current = rng.random((POP, 7))
        current[0] = previous
        current[1:12] = np.clip(previous + rng.normal(0, 0.03, (11, 7)), 0, 1)
        rank, gate, extra, full, original_gates, heldout_gates = objective(
            current, eta, left, alignment, mirror, operator)
        # Evaluate the prior scale's minimum at this new eta to quantify the local carry-over.
        anchor_rank, anchor_gate, anchor_extra, _, _, _ = objective(previous[None, :], eta,
                                                                    left, alignment, mirror, operator)
        for _ in range(GENERATIONS):
            order = rng.permutation(POP)
            position = order.argsort()[:, None]
            offsets = rng.choice(np.arange(1, POP), 3, replace=False)
            a, b, c = current[order[(position + offsets) % POP]].transpose(1, 0, 2)
            mutant = np.clip(a + F * (b - c), 0, 1)
            cross = rng.random(current.shape) < CR
            cross[np.arange(POP), rng.integers(7, size=POP)] = True
            trial = np.where(cross, mutant, current)
            trial_rank, trial_gate, trial_extra, trial_full, trial_original, trial_residuals = objective(
                trial, eta, left, alignment, mirror, operator)
            better = trial_rank <= rank
            current[better], rank[better], gate[better] = trial[better], trial_rank[better], trial_gate[better]
            extra[better], full[better] = trial_extra[better], trial_full[better]
            heldout_gates[better] = trial_residuals[better]
            original_gates[better] = trial_original[better]
        ix = int(rank.argmin())
        previous = current[ix].copy()
        rows.append({
            "scale": scale, "eta_degrees": float(np.degrees(eta)), "seed": seed,
            "gate": float(gate[ix]), "delta_degrees": float(extra[ix, 0]),
            "mee_meV": float(extra[ix, 1]), "quark_jarlskog": float(extra[ix, 2]),
            "heldout_tolerance_multipliers": heldout_gates[ix].tolist(),
            "original_tolerance_multipliers": original_gates[ix].tolist(),
            "unit_coordinates": full[ix].tolist(),
            "eligible": bool(gate[ix] <= 1 and extra[ix, 0] >= 180),
            "previous_minimum_at_this_eta": {
                "gate": float(anchor_gate[0]), "delta_degrees": float(anchor_extra[0, 0]),
                "mee_meV": float(anchor_extra[0, 1]),
                "rank": float(anchor_rank[0]),
            },
        })
    return rows


def main():
    prior = json.loads((ROOT / "experiments/2026-12-11-iter201/output-phase.txt").read_text())
    components = []
    for component in prior:
        # The registered start is the feasible reflected witness with smallest |eta|.
        start = min((f for f in component["fits"] if f["gate"] <= 1 and f["delta"] >= 180),
                    key=lambda f: abs(f["eta_degrees"]))
        paths = {str(seed): continue_path(component, start, seed)
                 for seed in range(20201, 20205)}
        components.append({"operator": component["operator"],
                           "alignment": component["alignment"], "signs": component["signs"],
                           "mirror": component["mirror"], "start_seed": start["seed"],
                           "start_eta_degrees": start["eta_degrees"], "paths": paths})
    result = {"probe": 241, "iteration": 202, "scales": SCALES,
                      "population": POP, "generations": GENERATIONS,
                      "differential_factor": F, "crossover": CR,
              "gate_residual_labels": {
                  "original": ["|Vus|", "md/ms", "md/me ratio q", "sin²(theta12)",
                               "sin²(theta23)", "sin²(theta13)"],
                  "heldout": ["alpha_q", "gamma_q", "|Vtd/Vts|"],
              },
                      "components": components}
    output = Path(__file__).with_name("output-path-continuation.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
