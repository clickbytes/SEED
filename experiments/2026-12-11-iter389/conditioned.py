import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
tiles=[(i/128,(i+1)/128) for i in range(64)]+[(i/32,(i+1)/32) for i in range(16,160)]
with contextlib.redirect_stdout(StringIO()):
    scan=runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=tiles,phase_caps=((57,.544),),n_segments=1024,tighten_triangles=True))
rows=scan["rows"]
summary={str(phase):min(r["gap_lower_meV"] for r in rows if r["delta_deg"]==phase)
         for phase in (255.,257.5)}
print(json.dumps(dict(bounds=summary,unresolved=[r for r in rows if r["gap_lower_meV"]<=0],
                      rows=rows),indent=2))
