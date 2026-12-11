"""Registered local m_bb sensitivity audit of existing CSD2 witnesses.

This does not search for or rank new witnesses. It perturbs only the
charged-lepton relative phase around stored iter200/201 complete points.
"""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
HOLD = runpy.run_path(str(ROOT / "2026-12-11-iter200" / "lepton_holdout.py"))
PHASE = json.loads((ROOT / "2026-12-11-iter201" / "output-phase.txt").read_text())
INVERSE = HOLD["INVERSE"]
LOW, HIGH = INVERSE["LOW"], INVERSE["HIGH"]
ETA_STEPS = np.array([-2., -1., 0., 1., 2.])


def point_eval(unit, left, alignment, operator, eta_deg):
    eta = np.deg2rad(eta_deg)
    gates, model, _ = INVERSE["evaluate"](
        np.asarray(unit)[None, :], left, alignment, 1, operator, np.array([eta]))
    prediction = HOLD["held_out"](
        model, left, alignment, operator,
        np.array([eta]))[0]
    return float(gates[0]), prediction


def main():
    holdout = json.loads((ROOT / "2026-12-11-iter200" / "output-holdout.txt").read_text())
    conditioned206 = json.loads((ROOT / "2026-12-11-iter206" / "output-conditioned.txt").read_text())
    result = {"protocol": {
        "eta_offsets_degrees": ETA_STEPS.tolist(),
        "gate_rule": "existing inverse_factor gate <= 1; no refit",
        "witnesses": "all stored 200 branch extrema (0_0_max/min) and all four 201 complete fits",
        "mass_method": "existing held_out direct matrix element; its independent two-term triangle consistency assertion is retained",
        "interpretation": "local fixed-witness phase perturbations, not a population interval or global profile"
    }, "components": [], "iter206_fixed_eta": []}

    for comp200 in holdout:
        op = tuple(comp200["operator"])
        alignment = int(comp200["alignment"] == "120")
        left = INVERSE["up_rotation"](comp200["signs"])
        phase_comp = next(x for x in PHASE if x["operator"] == list(op)
                          and x["alignment"] == comp200["alignment"]
                          and x["signs"] == comp200["signs"])
        witnesses = []
        for key in ("0_0_max", "0_0_min"):
            row = comp200["extrema"][key]
            unit = (np.asarray(row["conditioned_inputs"]) - LOW) / (HIGH - LOW)
            eta0 = 0.
            witnesses.append({"source": "iter200", "branch": "delta<180",
                              "id": key, "unit": unit.tolist(), "eta_deg": eta0,
                              "stored_gate": row["score"]})
        # Iter201 recorded complete fits on the reflected/alternate CP branch.
        for row in phase_comp["fits"]:
            unit = np.asarray(row["unit_coordinates"][:7])
            witnesses.append({"source": "iter201", "branch": "delta>180",
                              "id": f"seed-{row['seed']}", "unit": unit.tolist(),
                              "eta_deg": row["eta_degrees"], "stored_gate": row["gate"]})
        rows = []
        for w in witnesses:
            vals = []
            for offset in ETA_STEPS:
                gate, prediction = point_eval(w["unit"], left, alignment, op,
                                              w["eta_deg"] + offset)
                vals.append({"eta_offset_deg": float(offset), "eta_deg": w["eta_deg"] + float(offset),
                             "gate": gate, "delta_deg": float(prediction[0]),
                             "m_bb_meV": float(prediction[1]), "J_q": float(prediction[2]),
                             "feasible": bool(gate <= 1.)})
            feasible = [x["m_bb_meV"] for x in vals if x["feasible"]]
            rows.append({**w, "profile": vals,
                         "feasible_m_bb_range_meV": [min(feasible), max(feasible)] if feasible else None,
                         "feasible_eta_offset_range_deg": [min(x["eta_offset_deg"] for x in vals if x["feasible"]),
                                                           max(x["eta_offset_deg"] for x in vals if x["feasible"])] if feasible else None})
        result["components"].append({"operator": list(op), "alignment": comp200["alignment"],
                                     "signs": comp200["signs"], "witnesses": rows})

        comp206 = next(x for x in conditioned206 if x["operator"] == list(op)
                       and x["alignment"] == comp200["alignment"]
                       and x["signs"] == comp200["signs"])
        selected = sorted((r for r in comp206["runs"] if r["half"] == 1 and r["gate"] < 1),
                          key=lambda r: r["rank"])[:3]
        fixed_rows = []
        for r in selected:
            pred = HOLD["held_out"](np.asarray(r["physical_inputs"])[None, :],
                                     left, alignment, op, np.array([0.]))[0]
            np.testing.assert_allclose([pred[0], pred[1]],
                                       [r["lepton"][0], r["lepton"][1]],
                                       rtol=0, atol=1e-8)
            fixed_rows.append({"seed": r["seed"], "rank": r["rank"], "gate": r["gate"],
                               "delta_deg": float(pred[0]), "m_bb_meV": float(pred[1]),
                               "eta_deg": 0., "mass_delta_independently_recomputed": True})
        result["iter206_fixed_eta"].append({"operator": list(op), "alignment": comp200["alignment"],
                                            "signs": comp200["signs"], "branch": "delta>180",
                                            "selected_best_three_by_rank": fixed_rows})

    # Conditional separation of 102 and 120 for the shared (6,2/3,9/2) operator.
    shared = [c for c in result["components"] if c["operator"] == [6, 2/3, 4.5]]
    summary = {}
    for branch in ("delta<180", "delta>180"):
        ranges = {}
        for alignment_name in ("102", "120"):
            comp = next(c for c in shared if c["alignment"] == alignment_name)
            values = [m for w in comp["witnesses"] if w["branch"] == branch
                      for m in (w["feasible_m_bb_range_meV"] or [])]
            ranges[alignment_name] = [min(values), max(values)] if values else None
        a, b = ranges["102"], ranges["120"]
        if a and b:
            gap = max(0., max(a[0], b[0]) - min(a[1], b[1]))
            center_difference = abs((sum(a)/2) - (sum(b)/2))
            pooled_center = (sum(a)/2 + sum(b)/2)/2
            summary[branch] = {"ranges_meV": ranges, "nonoverlap_gap_meV": gap,
                               "midpoint_difference_meV": center_difference,
                               "midpoint_difference_fraction_of_pooled_midpoint": center_difference/pooled_center,
                               "required_one_sigma_fractional_precision_for_1sigma_midpoint_separation": center_difference/(2*pooled_center)}
    result["conditional_102_vs_120_sensitivity"] = summary
    share206 = [c for c in result["iter206_fixed_eta"] if c["operator"] == [6, 2/3, 4.5]]
    mass_ranges = {name: [min(r["m_bb_meV"] for r in c["selected_best_three_by_rank"]),
                          max(r["m_bb_meV"] for r in c["selected_best_three_by_rank"])]
                   for name in ("102", "120")
                   for c in share206 if c["alignment"] == name}
    if set(mass_ranges) == {"102", "120"}:
        a, b = mass_ranges["102"], mass_ranges["120"]
        midpoint_difference = abs(sum(a) / 2 - sum(b) / 2)
        pooled_midpoint = (sum(a) / 2 + sum(b) / 2) / 2
        result["iter206_alignment_precision"] = {
            "ranges_meV": mass_ranges,
            "midpoint_difference_meV": midpoint_difference,
            "midpoint_difference_fraction_of_pooled_midpoint": midpoint_difference / pooled_midpoint,
            "one_sigma_fractional_precision_each_for_1sigma_separation_if_independent_equal_gaussian_errors": midpoint_difference / (np.sqrt(2) * pooled_midpoint),
            "one_sigma_fractional_precision_each_for_3sigma_separation_if_independent_equal_gaussian_errors": midpoint_difference / (3 * np.sqrt(2) * pooled_midpoint),
            "caveat": "conditional best-three numerical witnesses; seeds are not independent samples and their spread is not an uncertainty interval"
        }
    out = Path(__file__).with_name("results.json")
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(out), "summary": summary,
                      "component_witness_counts": [(c["alignment"], c["operator"], len(c["witnesses"])) for c in result["components"]]}, indent=2))


if __name__ == "__main__":
    main()
