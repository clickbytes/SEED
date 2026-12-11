"""Reproduce the per-operator exact-zero shortlist."""

import json
import runpy
from pathlib import Path


ROOT = Path(__file__).parent.parent
PREVIOUS = ROOT / "2026-12-11-iter209"
SCAN = runpy.run_path(str(PREVIOUS / "widen_catalogue.py"))


def run():
    old = json.loads((PREVIOUS / "output-catalogue.txt").read_text())
    known = {tuple(row["operator"]) for row in old["grid_hits"]} | {
        tuple(row["operator"]) for row in old["refined"]
        if any(fit["rank"] <= 1 for fit in row["fits"])
    } | SCAN["RETAINED"]
    grid = SCAN["scan"]()
    assert len(grid) == old["grid_groups"]
    best = {}
    for row in sorted(grid, key=lambda row: row["best_rank"]):
        operator = tuple(row["operator"])
        if row["mirror"] == 1 and operator not in known:
            best.setdefault((operator, row["alignment"]), row)
    assert len(known) == 3 and len(best) == 52
    fits = [row | {"fit": SCAN["fit"](row, 21701)} for row in best.values()]
    fits.sort(key=lambda row: row["fit"]["rank"])
    found = sorted({tuple(row["operator"]) for row in fits if row["fit"]["rank"] <= 1})
    return {"grid_strata": len(grid), "known": sorted(known), "fits": fits, "new_classes": found}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
