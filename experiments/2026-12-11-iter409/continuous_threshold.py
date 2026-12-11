import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
prior=p["p"]["read"](369,"output-free-phase.txt")
rows=[]
for row in p["cases"]:
    k=row["target"]
    m0sq=1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]])
    basis=[u[:,None,:]*u[None,:,:] for u in p["archived_matrices"](row).values()]

    def direct(x):
        masses=np.sqrt(x[0]**2+m0sq)
        return [v@(masses*np.exp(1j*np.array([x[1+2*i],x[2+2*i],0.])))
                for i,v in enumerate(basis)]

    def eq(x):
        a,b=direct(x)
        return np.array([abs(a[0,0])**2-9,abs(b[0,0])**2-9,abs(a[0,1])**2-abs(b[0,1])**2])/9

    def margin(x):
        return x[-1]+np.array([x[2],-x[2],x[4],-x[4]])

    trials=[]
    anchors=[r for r in prior if r["delta_deg"]==k["delta_deg"] and r["best"]]
    starts=[[mass]+r["best"]["parameters"] for r in anchors for mass in (r["m1_meV"],2.,4.,5.)]
    for seed in starts:
        opt=minimize(lambda x:x[-1],seed,method="SLSQP",
                     bounds=[(0,5),(-2*np.pi,2*np.pi),(-np.pi,np.pi)]*1+
                            [(-2*np.pi,2*np.pi),(-np.pi,np.pi),(0,np.pi)],
                     constraints=[dict(type="eq",fun=eq),dict(type="ineq",fun=margin)],
                     options=dict(maxiter=200,ftol=1e-12))
        good=bool(max(abs(eq(opt.x)))<1e-9 and min(margin(opt.x))>=-1e-9)
        trials.append(dict(parameters=opt.x.tolist(),error=float(max(abs(eq(opt.x)))),
                           verified=good,status=bool(opt.success)))
    good=[s for s in trials if s["verified"]]
    best=min(good,key=lambda q:q["parameters"][-1]) if good else None
    if best:
        x=np.array(best["parameters"])
        A,B=direct(x)
        for matrix in (A,B):
            np.testing.assert_allclose(np.linalg.svd(matrix,compute_uv=False),
                                       np.sqrt(x[0]**2+m0sq)[::-1],atol=1e-10)
        best.update(displacement_deg=float(np.degrees(x[-1])),emu_meV=float(abs(A[0,1])))
    rows.append(dict(phase=k["delta_deg"],verified=len(good),best=best,trials=trials))
print(json.dumps(rows,indent=2))
