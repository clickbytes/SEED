"""Reproduce the vertex bound and replay existing catalogue controls."""
import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent


def previous(iteration, name):
    return EXPERIMENTS / f"2026-12-11-iter{iteration}" / name


def read(iteration, name):
    return json.loads(previous(iteration, name).read_text(encoding="utf-8-sig"))


def tau_review():
    rows = []
    for candidate in read(219, "results.json")["alignments"]:
        audit = candidate["independent_forward"]
        solar, atmospheric, reactor = audit["mixing_angles"]
        phase = np.deg2rad(audit["delta_from_j_and_moduli_deg"])
        a = np.sqrt(solar * atmospheric)
        b = np.sqrt((1 - solar) * (1 - atmospheric) * reactor)
        tau_probability = a*a + b*b - 2*a*b*np.cos(phase)
        assert abs(tau_probability - 1/6) < 1e-12
        rows.append({"alignment": candidate["alignment"], "solar": solar, "reactor": reactor,
                     "tau_probability_from_four_observables": float(tau_probability)})
    return rows


def main():
    geometry = runpy.run_path(str(previous(210, "negative_mirror_bound.py")))
    review = runpy.run_path(str(previous(218, "positive_mirror_roots.py")))
    inverse = review["Q206"]
    low, high = inverse["LOW"], inverse["HIGH"]
    operators = [tuple(op) for op in review["TARGETS"]]
    sign_sets = list(product((1, -1), repeat=2))
    # Outward rounding by more than 1e-4 on the observed corner extrema.
    p_low, p_high, x_max, rd_max = 0.038, 0.044, 0.023, 0.052
    h11_max = rd_max**2 + p_high * (1 - rd_max**2)
    h12_min = (1 - rd_max**2) * np.sqrt(p_low * (1 - p_high) - x_max**2)
    ceiling = {op: (op[1] - op[0]) / op[1] * h11_max / h12_min for op in operators}
    assert 0 < low[2] <= high[2] < rd_max and min(ceiling.values()) > 0
    assert max(ceiling.values()) < review["ZMIN"]
    saved_corners = read(210, "output-negative-mirror-bound.json")
    saved_signs = {tuple(row["signs"]): row for row in saved_corners["results"]}
    rng = np.random.default_rng(22001)
    checks = []
    for signs in sign_sets:
        left = geometry["INV"]["up_rotation"](signs)
        corners = geometry["affine_s2_corners"](left)
        for corner, old in zip(corners, saved_signs[signs]["s2_corner_values"], strict=True):
            np.testing.assert_allclose([corner["s_squared"], corner["x"]],
                                       [old["s_squared"], old["x"]], atol=1e-12, rtol=0)
            assert p_low < corner["s_squared"] < p_high and abs(corner["x"]) < x_max
        points = rng.uniform(low, high, size=(2048, len(low)))
        boundary = np.tile((low + high) / 2, (16, 1))
        indices = [0, 1, 2, 4]
        boundary[:, indices] = np.where(list(product((False, True), repeat=4)),
                                        high[indices], low[indices])
        points = np.vstack((points, boundary))
        for op in operators:
            roots, valid = inverse["roots"](points, left, 1, op)
            minus = roots[valid, 0]
            assert len(minus) and np.all((0 < minus) & (minus <= ceiling[op]))
            checks.append({"signs": signs, "operator": op, "real_points": len(minus),
                           "largest_minus_z": float(np.max(minus))})

    controls = review["validate_known_witnesses"]()
    assert len(controls) == 4 and all(row["root_index"] == 1 for row in controls)
    grid = read(209, "output-catalogue.txt")
    seen = grid["grid_hits"] + [row for row in grid["refined"]
                                if any(fit["rank"] <= 1 for fit in row["fits"])]
    seen += [row for row in read(216, "output-refinement.txt")["fits"] if row["fit"]["rank"] <= 1]
    for row in seen:
        op = tuple(row["operator"])
        assert row["mirror"] == 1 and op[0] != op[1]
        required_root = 1 if op in operators or op[0] > op[1] else 0
        assert row["root"] == required_root
    summary = read(212, "output-interval-quadratics.json")["summary"]
    assert summary["classes"] == summary["classes_pruned_one_root_all_signs"] + len(operators) + 2
    remaining = (summary["classes"] - summary["cx_equals_cy"]) * len(sign_sets) * 2
    results = {"corner_boxes": len(sign_sets), "h11_max": float(h11_max),
               "h12_min": float(h12_min), "z_floor": review["ZMIN"],
               "z_ceilings": [{"operator": op, "z_max": float(ceiling[op])} for op in operators],
               "controls": checks, "viable_211_witnesses": len(controls),
               "passing_records_kept_209_216_including_repeats": len(seen),
               "original_discrete_strata": grid["grid_groups"], "remaining_at_most": remaining,
               "angle_dependency_check": tau_review()}
    output = HERE / "output-vertex.json"
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
