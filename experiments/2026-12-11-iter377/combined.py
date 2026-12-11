import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    low = runpy.run_path(str(root / "2026-12-11-iter371/bound.py"),
                        init_globals=dict(caps=(1.,),angles=(45.,)))["rows"]
    mid = runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=[(1+i/16,1+(i+1)/16) for i in range(32)],
                          phase_caps=((45,.415),),n_segments=1024))["rows"]
high=json.loads((root / "2026-12-11-iter374/output-band.txt").read_text(encoding="utf-8-sig"))
rows=[]
for phase in (255.,257.5):
    a=min(r["lower_bound_meV"] for r in low if r["phase"]==phase)
    b=min(r["gap_lower_meV"] for r in mid if r["delta_deg"]==phase)
    c=high["bounds"][str(phase)]
    rows.append(dict(phase=phase,lower_bounds_meV=[a,b,c],cumulative_bound_meV=min(a,b,c)))
print(json.dumps(dict(bands_meV=[[0,1],[1,3],[3,5]],summary=rows,new_low=low,new_middle=mid),indent=2))
