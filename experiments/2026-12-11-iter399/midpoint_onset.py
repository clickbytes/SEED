import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
rows=[]
for row in p["cases"]:
    k=row["target"]
    a,b=p["archived_matrices"](row).values()
    a,b=[u*np.exp(-1j*np.angle(u[:,2]))[:,None] for u in (a,b)]
    relative=np.angle(b[0,:]/a[0,:])
    assert np.max(abs(a*np.exp(1j*relative)[None,:]-b))<1e-10
    phase_offset=np.angle(np.exp(2j*relative[1]))
    q=phase_offset/2
    c=a[0,:]**2*np.exp(1j*np.array([0,q,0]))
    m0sq=1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]])
    slope=float(abs(c[1:])@(5/np.sqrt(25+m0sq[1:])))
    assert slope<abs(c[0])

    def components(m):
        x=np.sqrt(m*m+m0sq)
        return c[1:]@x[1:],m*c[0]

    def lower(m):
        A,B=components(m)
        return abs(A)-abs(B)-3

    A0,B0=components(0.)
    assert abs(A0)>3 and lower(5)<0
    critical=brentq(lower,0,5,xtol=1e-13)
    assert lower(critical-1e-4)>0>lower(critical+1e-4)
    A,B=components(critical)
    f=np.angle(-A)-np.angle(B)
    phases=np.array([f,q,0.])
    masses=np.sqrt(critical**2+m0sq)
    F=(a*masses[None,:]*np.exp(1j*phases)[None,:])@a.T
    G=(b*masses[None,:]*np.exp(1j*(phases-2*relative))[None,:])@b.T
    assert abs(abs(F[0,0])-3)<1e-10 and np.max(abs(F-G))<1e-10
    assert abs(c[0])*5-abs(components(5)[0])<3
    rows.append(dict(dirac_phase=k["delta_deg"],midpoint_displacement_deg=float(np.degrees(abs(q))),
                     first_contact_meV=critical,slope_abs_A_upper=slope,
                     first_column_weight=float(abs(c[0])),below_meV=float(lower(critical-1e-4)),
                     above_meV=float(lower(critical+1e-4)),matrix_difference_meV=float(np.max(abs(F-G)))))
print(json.dumps(rows,indent=2))
