import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    low = runpy.run_path(str(root / "2026-12-11-iter371/bound.py"),
                        init_globals=dict(caps=(.5,),angles=(50.,)))["rows"]
    mid = runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=[(.5+i/16,.5+(i+1)/16) for i in range(72)],
                          phase_caps=((50,.467),),n_segments=768))["rows"]
summary=[]
for phase in (255.,257.5):
    a=min(r["lower_bound_meV"] for r in low if r["phase"]==phase)
    b=min(r["gap_lower_meV"] for r in mid if r["delta_deg"]==phase)
    summary.append(dict(phase=phase,lower_bounds_meV=[a,b],bound_meV=min(a,b)))
unresolved=[r for r in mid if r["gap_lower_meV"]<=0]
print(json.dumps(dict(summary=summary,unresolved=unresolved,low=low,covered=mid),indent=2))
