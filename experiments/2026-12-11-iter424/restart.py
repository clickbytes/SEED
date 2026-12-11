import contextlib
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
src=root/"2026-12-11-iter410/output-refined-half.txt"
loaded=json.loads(src.read_text(encoding="utf-8-sig"))
tiles=sorted({tuple(r["m1_meV"]) for r in loaded["rows"]})
assert len(tiles)==367


def cover(boxes,n):
    with contextlib.redirect_stdout(StringIO()):
        return runpy.run_path(str(root/"2026-12-11-iter372/circle_cover.py"),
            init_globals=dict(mass_slices=boxes,phase_caps=((58.75,.564),),
                              n_segments=n,tighten_triangles=True))["rows"]


c=cover(tiles,1536)
bad={tuple(r["m1_meV"]) for r in c if r["gap_lower_meV"]<=0}
fine=[(lo+(hi-lo)*i/4,lo+(hi-lo)*(i+1)/4) for lo,hi in sorted(bad) for i in range(4)]
rows=[r for r in c if tuple(r["m1_meV"]) not in bad]+(cover(fine,6144) if fine else [])
bounds={}
for d in (255.,257.5):
    these=[r for r in rows if r["delta_deg"]==d]
    archive=sorted(tuple(map(Fraction,r["m1_meV"])) for r in these)
    assert archive[0][0]==0 and archive[-1][1]==5
    assert all(a[1]==b[0] for a,b in zip(archive[:-1],archive[1:]))
    bounds[str(d)]=min(r["gap_lower_meV"] for r in these)
print(json.dumps(dict(bounds=bounds,coarse_unresolved=len(bad),
                      unresolved=[r for r in rows if r["gap_lower_meV"]<=0],rows=rows),indent=2))
