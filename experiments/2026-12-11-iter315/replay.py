import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
src = root / "2026-12-11-iter313/output-fixed-mass.txt"
rows = json.loads(src.read_text(encoding="utf-8-sig"))
a = runpy.run_path(str(root / "2026-12-11-iter306/independent_pair.py"),
                   init_globals={"audit_rows": [(r["reactor_sin2"],r) for r in rows]})["archive"]
for case in a:
    for sample in case["samples"]:
        assert abs(sample["atmospheric_eV2"]-.002514)<1e-13
        assert abs(sample["coords"]["DCP"]-255)<1e-7
        assert all(t["DMA_scalar_one_error"] for t in sample["retrospective_checks"].values())
        assert .0000738 <= sample["solar_eV2"] <= .0000762
assert len(a) == 4 and sum(len(r["samples"]) for r in a) == sum(
    sum(t["verified"] for t in row["trials"]) for row in rows)
print(json.dumps(a,indent=2))
