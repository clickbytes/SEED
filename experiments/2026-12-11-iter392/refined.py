import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
tiles=[(i/128,(i+1)/128) for i in range(64)]+[(i/32,(i+1)/32) for i in range(16,160)]


def cover(boxes,n):
    with contextlib.redirect_stdout(StringIO()):
        return runpy.run_path(str(root / "2026-12-11-iter372/circle_cover.py"),
            init_globals=dict(mass_slices=boxes,phase_caps=(globals().get("phase_cap",(58,.555)),),
                              n_segments=n,tighten_triangles=True))["rows"]


coarse=cover(tiles,768)
bad={tuple(r["m1_meV"]) for r in coarse if r["gap_lower_meV"]<=0}
smaller=[(lo+(hi-lo)*i/4,lo+(hi-lo)*(i+1)/4) for lo,hi in sorted(bad) for i in range(4)]
refined=cover(smaller,3072) if smaller else []
final=[r for r in coarse if tuple(r["m1_meV"]) not in bad]+refined
assert len(final)==2*(len(tiles)+3*len(bad))
if globals().get("additional_refinement",False):
    remaining={tuple(r["m1_meV"]) for r in final if r["gap_lower_meV"]<=0}
    pairs=[p for lo,hi in sorted(remaining) for p in ((lo,(lo+hi)/2),((lo+hi)/2,hi))]
    final=[r for r in final if tuple(r["m1_meV"]) not in remaining]+(cover(pairs,6144) if pairs else [])
summary={str(phase):min(r["gap_lower_meV"] for r in final if r["delta_deg"]==phase)
         for phase in (255.,257.5)}
print(json.dumps(dict(bounds=summary,coarse_unresolved=len(bad),
                      unresolved=[r for r in final if r["gap_lower_meV"]<=0],
                      rows=final),indent=2))
