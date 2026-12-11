import contextlib
from io import StringIO
import itertools
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
rows=[]
for row in p["cases"]:
    k=row["target"]
    m0sq=1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]])
    basis=[u[:,None,:]*u[None,:,:] for u in p["archived_matrices"](row).values()]
    d=np.deg2rad(57)

    def direct(x):
        masses=np.sqrt(x[0]**2+m0sq)
        return [v@(masses*np.exp(1j*np.array([x[1+2*i],x[2+2*i],0.])))
                for i,v in enumerate(basis)]

    def observables(x):
        a,b=direct(x)
        return np.array([abs(a[0,0]),abs(b[0,0]),abs(a[0,1]),abs(b[0,1])])

    def eq(x):
        a,b,c,e=observables(x)
        return [a-b,c-e]

    def margin(x):
        ee=observables(x)[0]
        return [x[-1]-(ee-3),x[-1]+(ee-3)]

    trials=[]
    for mass,w,z in itertools.product((.5,2.5,4.5),(-2.,0.,2.),(-2.,0.,2.)):
        start=[mass,w,-.7,z,.7,1.]
        opt=minimize(lambda x:x[-1], start,method="SLSQP",
            bounds=[(0,5),(-2*np.pi,2*np.pi),(-d,d),(-2*np.pi,2*np.pi),(-d,d),(0,10)],
            constraints=[dict(type="eq",fun=eq),dict(type="ineq",fun=margin)],
            options=dict(maxiter=160,ftol=1e-12))
        good=bool(max(map(abs,eq(opt.x)))<1e-9 and min(margin(opt.x))>=-1e-9)
        trials.append(dict(parameters=opt.x.tolist(),moduli=observables(opt.x).tolist(),
                           verified=good,status=bool(opt.success)))
    good=[s for s in trials if s["verified"]]
    best=min(good,key=lambda q:q["parameters"][-1]) if good else None
    if best:
        x=np.array(best["parameters"])
        for matrix in direct(x):
            np.testing.assert_allclose(np.linalg.svd(matrix,compute_uv=False),
                                       np.sqrt(x[0]**2+m0sq)[::-1],atol=1e-9)
    rows.append(dict(phase=k["delta_deg"],verified=len(good),best=best,trials=trials))
print(json.dumps(rows,indent=2))
