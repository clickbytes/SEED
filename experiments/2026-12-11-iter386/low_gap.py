import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
high=json.loads((root / "2026-12-11-iter382/output-wider-cover.txt").read_text(encoding="utf-8-sig"))
with contextlib.redirect_stdout(StringIO()):
    low = runpy.run_path(str(root / "2026-12-11-iter371/bound.py"),
                        init_globals=dict(caps=(.0625,),angles=(55.,)))["rows"]
    mid = runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=[(i/512,(i+1)/512) for i in range(32,64)],
                          phase_caps=((55,.521),),n_segments=1024))["rows"]
rows=[]
for phase in (255.,257.5):
    a=min(r["lower_bound_meV"] for r in low if r["phase"]==phase)
    b=min(r["gap_lower_meV"] for r in mid if r["delta_deg"]==phase)
    c=next(r["lower_bounds_meV"][1] for r in high["summary"] if r["phase"]==phase)
    rows.append(dict(phase=phase,lower_bounds_meV=[a,b,c],cumulative_bound_meV=min(a,b,c)))
print(json.dumps(dict(bands_meV=[[0,.0625],[.0625,.125],[.125,5]],summary=rows,new_low=low,
                      new_middle=mid),indent=2))
