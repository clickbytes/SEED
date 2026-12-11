import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import root

rootdir=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(rootdir/"2026-12-11-iter365/lift.py"))
prior=globals().get("override_seeds",p["p"]["read"](409,"output-threshold.txt"))
cases=globals().get("override_cases",p["cases"])
rows=[]
target=globals().get("ee_target",3.)
for row,old in zip(cases,prior,strict=True):
    k=row["target"]
    m0sq=1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]])
    basis=[u[:,None,:]*u[None,:,:] for u in p["archived_matrices"](row).values()]
    x=old["best"]["parameters"]

    def components(m,d):
        scale=np.sqrt(m*m+m0sq)
        return [(q[:,:,1]*scale[1]*np.exp(1j*d)+q[:,:,2]*scale[2],q[:,:,0]*m)
                for q in basis]

    signs=globals().get("override_signs")
    if signs is None:
        signs=[]
        for (a,b),i in zip(components(x[0],x[-1]),(1,3),strict=True):
            signs.append(np.sign(np.sin(x[i]+np.angle(a[0,0].conjugate()*b[0,0]))))

    def matrices(m,d):
        out=[]
        for (a,b),s in zip(components(m,d),signs,strict=True):
            A,B=a[0,0],b[0,0]
            cos=(target**2-abs(A)**2-abs(B)**2)/(2*abs(A*B))
            phase=s*np.arccos(cos)-np.angle(A.conjugate()*B)
            out.append(a+b*np.exp(1j*phase))
        return out

    def gap(m,d):
        a,b=matrices(m,d)
        return abs(b[0,1])-abs(a[0,1])

    controls=[]
    for w in (1e-4,5e-5):
        def F(z):
            m,d=z
            return [gap(m,d),(gap(m+w,d)-gap(m-w,d))/(2*w)]

        sol=root(F,[x[0],x[-1]],tol=1e-10)
        m,d=sol.x
        assert np.max(np.abs(F(sol.x)))<1e-8
        for B in matrices(m,d):
            assert abs(abs(B[0,0])-target)<1e-10
            np.testing.assert_allclose(np.linalg.svd(B,compute_uv=False),np.sqrt(m*m+m0sq)[::-1],atol=1e-10)
        controls.append(dict(step_meV=w,m1_meV=float(m),cap_deg=float(np.degrees(d)),
            mass_curvature_meV_inverse=float((gap(m+w,d)-2*gap(m,d)+gap(m-w,d))/w**2),
            angle_slope_meV_per_radian=float((gap(m,d+w)-gap(m,d-w))/(2*w)),
            residual=F(sol.x)))
    result=dict(phase=k["delta_deg"],circle_signs=[int(s) for s in signs],controls=controls)
    if "fold_test_offsets" in globals():
        from scipy.optimize import brentq

        h=controls[-1]
        predicted=float(np.sqrt(-2*h["angle_slope_meV_per_radian"]/h["mass_curvature_meV_inverse"]))
        test=[]
        for deg in fold_test_offsets:
            eps=np.deg2rad(deg)
            a=brentq(lambda q:gap(q,d+eps),m-.6,m,xtol=1e-13)
            b=brentq(lambda q:gap(q,d+eps),m,m+.6,xtol=1e-13)
            assert abs(gap(a,d+eps))<1e-10 and abs(gap(b,d+eps))<1e-10
            below=[float(gap(q,d-eps)) for q in (a,m,b)]
            assert min(below)>0
            test.append(dict(offset_deg=deg,masses_meV=[a,b],below_control_gaps_meV=below,
                             half_separation_over_sqrt=float((b-a)/(2*np.sqrt(eps)))))
        result.update(derivative_prediction=predicted,fold_tests=test)
    rows.append(result)
print(json.dumps(rows,indent=2))
