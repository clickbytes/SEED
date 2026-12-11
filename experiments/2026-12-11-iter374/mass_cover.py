import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    s = runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
        init_globals=dict(mass_slices=[(3+i/16,3+(i+1)/16) for i in range(32)],
                          phase_caps=((45,.415),),n_segments=1024))
rows = s["rows"]
result = {phase:min(r["gap_lower_meV"] for r in rows if r["delta_deg"]==phase)
          for phase in (255.,257.5)}
assert len(rows)==64
print(json.dumps(dict(bounds=result,unresolved=sum(r["gap_lower_meV"]<=0 for r in rows),
                      rows=rows),indent=2))
