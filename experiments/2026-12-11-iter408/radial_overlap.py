import contextlib
from io import StringIO
import itertools
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
prior=p["p"]["read"](406,"output-phase-only.txt")
rows=[]
for row,g in zip(p["cases"],prior,strict=True):
    k=row["target"]
    m=np.sqrt(25+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
    u=p["archived_matrices"](row)
    phases=[g["phase_extrema"][0][1],g["phase_extrema"][1][0]]
    base=[]
    for (idx,v),phase in zip(u.items(),phases,strict=True):
        massive=(v[:,1:]*(m[1:]*np.exp(1j*np.array([phase,0.])))[None,:])@v[:,1:].T
        lift=m[0]*np.outer(v[:,0],v[:,0])
        a,b=massive[0,1],lift[0,1]
        base.append((massive,lift,abs(abs(a)-abs(b)),abs(a)+abs(b)))
    lo=max(x[2] for x in base)
    hi=min(x[3] for x in base)
    assert hi>lo
    target=(lo+hi)/2
    ee=[]
    for a,b,_,_ in base:
        x,y=a[0,1],b[0,1]
        t=(target**2-abs(x)**2-abs(y)**2)/(2*abs(x*y))
        assert abs(t)<=1
        ea=[]
        for sign in (-1,1):
            phase=sign*np.arccos(t)-np.angle(x.conjugate()*y)
            full=a+b*np.exp(1j*phase)
            assert abs(abs(full[0,1])-target)<1e-10
            np.testing.assert_allclose(np.linalg.svd(full,compute_uv=False),m[::-1],atol=1e-10)
            ea.append(float(abs(full[0,0])))
        ee.append(ea)
    rows.append(dict(dirac_phase=k["delta_deg"],m1_meV=5,common_emu_meV=target,radial_overlap_meV=[lo,hi],
                     ee_moduli_meV=ee,min_ee_gap_meV=min(abs(a-b) for a,b in itertools.product(*ee))))
print(json.dumps(rows,indent=2))
