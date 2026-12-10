"""Screen the complete published CSD2 Clebsch table, modulo overall scale."""

import json
import runpy
from fractions import Fraction
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter179" / "operator_screen.py"))
REST = [
    (3, 2/3, 3/2), (9/2, 1, 2), (6, 2, 3/2),
    (3, 1, 2/3), (9/2, 3/2, 1), (6, 2, 2),
    (3, 1, 1), (9/2, 3/2, 3/2), (6, 3, 1),
    (3, 3/2, 1/2), (9/2, 2, 1), (6, 9/2, 2/3),
    (3, 3/2, 2/3), (9/2, 3, 1/2), (6, 6, 1/2),
    (3, 2, 1/2), (9/2, 3, 2/3), (6, 6, 2/3),
    (3, 9/2, 1/6), (9/2, 9/2, 1/2),
    (3, 6, 1/6), (9/2, 9, 1/6),
]


def main():
    groups = {}
    for triple in PRIOR["TRIPLES"] + REST:
        x, y, z = (Fraction(value).limit_denominator(6) for value in triple)
        groups.setdefault((y/x, z/x), []).append(triple)
    representatives = [rows[0] for rows in groups.values()]
    coarse, fine = (PRIOR["screen"](representatives, n) for n in (65, 257))
    angles = PRIOR["NEUTRINO"]["ANGLES"]
    populations = sum(PRIOR["NEUTRINO"]["section"](r)[2].sum(axis=(1,3))
                      for r in (0.0299, 0.0290, 0.0308))
    support = [np.degrees(angles[row > 0]) for row in populations]
    for old, new, group in zip(coarse, fine, groups.values()):
        new["operator_triples"] = group
        interval = new["charged_angle_envelope_deg"]
        if old["q_pass"]:
            lo, hi = old["charged_angle_envelope_deg"]
            assert interval[0] <= lo+1e-10 and interval[1] >= hi-1e-10
        if interval:
            low, high = interval
            new["angle_grid_gap_deg"] = [
                float(np.maximum(0, np.maximum(low-grid, grid-high)).min()) for grid in support
            ]
    held = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter178" / "held_out.py"))
    for row in fine:
        if not any(row["csd2_grid_overlap"]):
            continue
        low, high = row["charged_angle_envelope_deg"]
        allowed = (np.degrees(angles) >= low) & (np.degrees(angles) <= high)
        profiles = [[], []]
        for ratio in (0.0299, 0.0290, 0.0308):
            eligible = PRIOR["NEUTRINO"]["section"](ratio)[2]
            for i, data in enumerate(profiles):
                points = np.argwhere(eligible[i] & allowed[None, :, None])
                if len(points):
                    data.append(held["profile"](ratio, i, points))
        row["held_out_profile"] = [
            held["envelope"](np.concatenate(data)) if data else None for data in profiles
        ]
    print(json.dumps({"operator_count": sum(map(len, groups.values())),
                      "class_count": len(groups),
                      "passing_classes": sum(bool(r["q_pass"]) for r in fine),
                      "overlapping_classes": sum(any(r["csd2_grid_overlap"]) for r in fine),
                      "results": fine}, indent=2))


if __name__ == "__main__":
    main()
