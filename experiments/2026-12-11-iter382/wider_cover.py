import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
tiles=[(i/128,(i+1)/128) for i in range(16,64)]+[(i/32,(i+1)/32) for i in range(16,160)]
with contextlib.redirect_stdout(StringIO()):
    low = runpy.run_path(str(root / "2026-12-11-iter371/bound.py"),
                        init_globals=dict(caps=(.125,),angles=(55.,)))["rows"]
    mid = runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=tiles,phase_caps=((55,.521),),n_segments=1024))["rows"]
summary=[]
for phase in (255.,257.5):
    a=min(r["lower_bound_meV"] for r in low if r["phase"]==phase)
    b=min(r["gap_lower_meV"] for r in mid if r["delta_deg"]==phase)
    summary.append(dict(phase=phase,lower_bounds_meV=[a,b],
                        unresolved=sum(r["gap_lower_meV"]<=0 for r in mid if r["delta_deg"]==phase),
                        bound_meV=min(a,b)))
unresolved=[r for r in mid if r["gap_lower_meV"]<=0]
print(json.dumps(dict(summary=summary,unresolved=unresolved,low=low,covered=mid),indent=2))
