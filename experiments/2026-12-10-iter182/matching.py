"""Reproduce the determinant-preserving CSD2 matching stress test."""

import json
import runpy
from pathlib import Path


FIT = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter181" / "joint_fit.py"))
SEEDS = range(18101,18105)


def witnesses(width):
    rows = []
    for alignment in (0, 1):
        extrema = {}
        for label, column in (("folded_delta",1), ("mee_meV",2)):
            for side, sign in (("min",1), ("max",-1)):
                trials = [FIT["optimize"](alignment, seed, column, sign, width) for seed in SEEDS]
                feasible = [row for row in trials if row["gate"] <= 1]
                extrema[f"{label}_{side}"] = min(feasible, key=lambda row: sign*row[label])
        rows.append(extrema)
    left = max(extreme["folded_delta_min"]["folded_delta"] for extreme in rows)
    right = min(extreme["folded_delta_max"]["folded_delta"] for extreme in rows)
    target, pair = None, []
    if left <= right:
        target = (left+right)/2
        for alignment in (0, 1):
            trials = [FIT["optimize"](alignment, seed, 1, match_width=width, target=target)
                      for seed in SEEDS]
            feasible = [row for row in trials if row["gate"] <= 1]
            pair.append(min(feasible, key=lambda row: abs(row["folded_delta"]-target)))
    return {
        "width": width, "extrema": rows, "common_target": target, "target_witnesses": pair,
        "overlap_demonstrated": bool(pair) and all(abs(row["folded_delta"]-target) <= 0.01 for row in pair),
    }


if __name__ == "__main__":
    print(json.dumps([witnesses(width) for width in (0.01, 0.02, 0.05)], indent=2))
