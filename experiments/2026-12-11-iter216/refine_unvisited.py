"""Reproduce the fixed follow-up to the catalogue shortlist."""

import json
import runpy
from pathlib import Path


ROOT = Path(__file__).parent.parent
PREVIOUS = ROOT / "2026-12-11-iter209"
SCAN = runpy.run_path(str(PREVIOUS / "widen_catalogue.py"))


def key(row):
    return (tuple(row["operator"]), row["alignment"], tuple(row["signs"]),
            row["mirror"], row["root"])


def run():
    old = json.loads((PREVIOUS / "output-catalogue.txt").read_text())
    excluded = {key(row) for row in old["refined"]}
    already_accepted = {key(row) for row in old["grid_hits"]} | {
        key(row) for row in old["refined"] if any(fit["gate"] <= 1 for fit in row["fits"])
    }
    known_classes = {row[0] for row in already_accepted} | SCAN["RETAINED"]
    grid = SCAN["scan"](mirrors=(1,))
    order = [row for row in sorted(grid, key=lambda row: row["best_rank"])
             if key(row) not in excluded]
    chosen = [row for alignment in ("102", "120")
              for row in [row for row in order if row["alignment"] == alignment][:8]]
    fits = [row | {"fit": SCAN["fit"](row, 21601)} for row in chosen]
    added_strata = [key(row) for row in fits
                    if row["fit"]["rank"] <= 1 and key(row) not in already_accepted]
    added_classes = sorted({row[0] for row in added_strata} - known_classes)
    return {"positive_mirror_strata": len(grid), "grid_draws": len(grid) * 2048,
            "new_feasible_strata": added_strata, "new_classes": added_classes, "fits": fits}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
