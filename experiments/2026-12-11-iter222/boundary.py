"""Reproduce the 221 control and continue the other witness on its box face."""
import json
import runpy
from pathlib import Path

import numpy as np


if __name__ == "__main__":
    prior = Path(__file__).resolve().parents[1] / "2026-12-11-iter221"
    solver = runpy.run_path(str(prior / "e17_midpoint.py"))
    data = json.loads((prior / "output-midpoint.txt").read_text(encoding="utf-8-sig"))
    entries = json.loads((solver["PRIOR"] / "results.json").read_text())["alignments"]
    lookup = {row["alignment"]: row for row in data["witnesses"]}
    results = []
    for row in entries:
        start = lookup[row["alignment"]]["unit"]
        row["best"]["unit_coordinates"] = start
        fixed = (5,) if row["alignment"] == "120" else ()
        if fixed:
            assert start[5] == 1
        results.append(solver["solve"](row, np.array(data["target"]), data["derived_solar"], fixed))
    print(json.dumps({**data, "witnesses": results}, indent=2))
