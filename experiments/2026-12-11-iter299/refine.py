import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
c = runpy.run_path(str(root / "2026-12-11-iter289/charged_curve.py"))
previous = c["read"](289, "output-charged-curve.txt")["rows"]
lo, hi = .0296, .0297
a, b = [next(row for row in previous if row["r"] == r) for r in (lo, hi)]
assert not a["pair"] and b["pair"]
indices = [i for i, t in enumerate(b["trials"]) if t["alignment"] == 120 and t["verified"]]
assert len(indices) == 2
starts = [c["starts120"][i] for i in indices]
warm = [b["trials"][i]["unit"] for i in indices]
rows = []
for _ in range(12):
    mid = (lo + hi) / 2
    kin = c["kinematics"](mid)
    trials = [c["solve"](kin, st, w) for st, w in zip(starts, warm)]
    hit = any(t["verified"] for t in trials)
    rows.append(kin | {"hit120": hit, "trials": trials})
    if hit:
        hi, warm = mid, [t["unit"] for t in trials]
    else:
        lo = mid
kin = c["kinematics"](hi)
check = [c["solve"](kin, st, None) for st in c["starts102"]]
assert any(t["verified"] for t in check)
print(json.dumps({"miss_r": lo, "hit_r": hi, "hit_kinematics": kin,
                  "search": rows, "check102": check}, indent=2))
