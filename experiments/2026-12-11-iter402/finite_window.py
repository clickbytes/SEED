import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
tiles=[(i/128,(i+1)/128) for i in range(64)]+[(i/32,(i+1)/32) for i in range(16,160)]


def cover(boxes,n):
    with contextlib.redirect_stdout(StringIO()):
        return runpy.run_path(str(root/"2026-12-11-iter372/circle_cover.py"),
            init_globals=dict(mass_slices=boxes,phase_caps=((57,.544),),n_segments=n,
                              tighten_triangles=True,ee_window=("2.99","3.01")))["rows"]


c=cover(tiles,768)
bad={tuple(r["m1_meV"]) for r in c if r["gap_lower_meV"]<=0}
fine=[(lo+(hi-lo)*i/4,lo+(hi-lo)*(i+1)/4) for lo,hi in sorted(bad) for i in range(4)]
rows=[r for r in c if tuple(r["m1_meV"]) not in bad]+(cover(fine,3072) if fine else [])
bounds={str(d):min(r["gap_lower_meV"] for r in rows if r["delta_deg"]==d) for d in (255.,257.5)}
assert len(rows)==2*(len(tiles)+3*len(bad))
print(json.dumps(dict(bounds=bounds,coarse_unresolved=len(bad),
                      unresolved=[r for r in rows if r["gap_lower_meV"]<=0],rows=rows),indent=2))
