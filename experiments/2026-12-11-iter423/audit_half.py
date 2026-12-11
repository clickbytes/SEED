import contextlib
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
prior=p["p"]["read"](410,"output-refined-half.txt")
rows=[]
for row in p["cases"]:
    k=row["target"]
    a=k["delta_deg"]
    boxes=sorted([r for r in prior["rows"] if r["delta_deg"]==a],key=lambda r:r["m1_meV"])
    ends=[tuple(map(Fraction,b["m1_meV"])) for b in boxes]
    assert ends[0][0]==0 and ends[-1][1]==5
    assert all(lo<hi for lo,hi in ends)
    assert all(u[1]==v[0] for u,v in zip(ends[:-1],ends[1:]))
    assert all(b["emu_enclosure_meV"]["120"][0]>b["emu_enclosure_meV"]["102"][1] for b in boxes)
    weakest=sorted(boxes,key=lambda r:r["gap_lower_meV"])[:6]
    counts=0
    for cell in weakest:
        lo,hi=cell["m1_meV"]
        for m in (lo,(lo+hi)/2,hi):
            masses=np.sqrt(m*m+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
            for idx,u in p["archived_matrices"](row).items():
                bound=cell["emu_enclosure_meV"][str(idx)]
                for d in np.deg2rad([-58.5,-29.25,0.,29.25,58.5]):
                    full=(u[:,1:]*(masses[1:]*np.exp(1j*np.array([d,0.])))[None,:])@u[:,1:].T
                    lift=m*np.outer(u[:,0],u[:,0])
                    e,f=full[0,0],lift[0,0]
                    if abs(e*f)<1e-14:
                        if abs(abs(e)-3)>1e-10:
                            continue
                        phases=[0]
                    else:
                        t=(9-abs(e)**2-abs(f)**2)/(2*abs(e*f))
                        if abs(t)>1:
                            continue
                        phases=[sgn*np.arccos(t)-np.angle(e.conjugate()*f) for sgn in (-1,1)]
                    for phase in phases:
                        M=full+lift*np.exp(1j*phase)
                        v=abs(M[0,1])
                        assert abs(abs(M[0,0])-3)<1e-10
                        assert bound[0]-1e-10<=v<=bound[1]+1e-10
                        counts+=1
    rows.append(dict(phase=a,tile_count=len(boxes),direct_controls=counts,
                     weakest_mass_tile=weakest[0]["m1_meV"],
                     verified_lower_gap=weakest[0]["gap_lower_meV"]))
print(json.dumps(rows,indent=2))
