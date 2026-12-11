import json
import math
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
src=root/"2026-12-11-iter338/output-interior.txt"
rows=json.loads(src.read_text(encoding="utf-8-sig"))["scan"]
cases=[r for r in rows if r["target"]["delta_deg"] in (256.30,257.55,258.80)]
assert len(cases)==3 and all(r["pair"] for r in cases)
seeds=[{"best":{"parameters":[4.1,0.,0.,0.,0.,math.radians(61.)]}} for r in cases]
runpy.run_path(str(root/"2026-12-11-iter413/tangent_contact.py"),init_globals=dict(
    override_cases=cases,override_seeds=seeds,override_signs=(-1,-1)))
