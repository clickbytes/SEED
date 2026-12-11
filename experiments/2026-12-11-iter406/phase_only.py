import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
rows=[]
for row in p["cases"]:
    k=row["target"]
    m0sq=1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]])
    d=np.deg2rad(57)
    coeff=np.array([u[0,:]*u[1,:] for u in p["archived_matrices"](row).values()])
    masses=np.sqrt(25+m0sq)
    variation=float(np.sum(abs(coeff[:,1:])*(5/masses[1:])))
    tail_slope=float(np.sum(abs(coeff[:,0])))
    assert variation<tail_slope
    bounds=[]
    extrema=[]
    for c in coeff:
        angle=float(np.angle(c[1]*c[2].conjugate()))
        candidates=[-d,d]+[x-angle for x in (0,np.pi,-np.pi,2*np.pi,-2*np.pi) if abs(x-angle)<=d]
        vals=[abs(masses[1]*c[1]*np.exp(1j*q)+masses[2]*c[2]) for q in candidates]
        lo,hi=np.argmin(vals),np.argmax(vals)
        tail=masses[0]*abs(c[0])
        bounds.append([float(vals[lo]-tail),float(vals[hi]+tail)])
        extrema.append([float(candidates[lo]),float(candidates[hi])])
    rows.append(dict(phase=k["delta_deg"],gap_lower_meV=bounds[1][0]-bounds[0][1],
                     emu_bounds_at_5_meV=bounds,phase_extrema=extrema,
                     massive_norm_lipschitz_upper=variation,light_radius_slope=tail_slope))
print(json.dumps(rows,indent=2))
