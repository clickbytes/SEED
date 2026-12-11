import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
prior=p["p"]["read"](413,"output-tangent.txt")
rows=[]
for row,contact in zip(p["cases"],prior,strict=True):
    k=row["target"]
    mid=contact["controls"][-1]
    mass=np.sqrt(mid["m1_meV"]**2+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
    d=np.deg2rad(mid["cap_deg"])
    aligned=[]
    for (a,u),sgn in zip(p["archived_matrices"](row).items(),contact["circle_signs"],strict=True):
        coeff=(u*mass[None,:])[:,None,:]*u[None,:,:]

        def direct(d):
            term2=coeff[:,:,1]*np.exp(1j*d)
            resultant=term2+coeff[:,:,2]
            e,f=resultant[0,0],coeff[0,0,0]
            cos=(9-abs(e)**2-abs(f)**2)/(2*abs(e*f))
            phase=sgn*np.arccos(cos)-np.angle(e.conjugate()*f)
            term1=coeff[:,:,0]*np.exp(1j*phase)
            return resultant+term1,term1,term2

        F,T1,T2=direct(d)
        dee_d=2*np.real(np.conj(F[0,0])*1j*T2[0,0])
        dee_l=2*np.real(np.conj(F[0,0])*1j*T1[0,0])
        light_response=-dee_d/dee_l
        emu=abs(F[0,1])
        raw=float(np.real(np.conj(F[0,1])*1j*(T2[0,1]+T1[0,1]*light_response))/emu)
        weight=-1 if a==102 else 1
        slopes=[float(weight*(abs(direct(d+h)[0][0,1])-abs(direct(d-h)[0][0,1]))/(2*h))
                for h in (1e-4,5e-5)]
        assert abs(weight*raw-slopes[-1])<1e-6
        assert abs(abs(F[0,0])-3)<1e-10
        aligned.append(dict(alignment=a,ee_light_derivative=float(dee_l),
                            light_phase_response=float(light_response),analytic_gap_derivative=weight*raw,
                            centered_gap_derivatives=slopes))
    assert abs(sum(q["analytic_gap_derivative"] for q in aligned)-mid["angle_slope_meV_per_radian"])<1e-6
    rows.append(dict(phase=k["delta_deg"],mass_curvature=mid["mass_curvature_meV_inverse"],details=aligned))
print(json.dumps(rows,indent=2))
