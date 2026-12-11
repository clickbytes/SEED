import contextlib
from io import StringIO
import itertools
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    prior = runpy.run_path(str(root / "2026-12-11-iter365/lift.py"))
rows = []
for row in prior["cases"]:
    k = row["target"]
    mats = prior["archived_matrices"](row)
    for m in (.5,1.,3.,5.):
        masses = np.sqrt(m*m+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
        blocks = [(u*masses[None,:])[:,None,:]*u[None,:,:] for u in mats.values()]

        def direct(x):
            return [q@np.exp(1j*np.array([x[2*i],x[2*i+1],0])) for i,q in enumerate(blocks)]

        def equality(x):
            a,b = direct(x)
            return np.array([abs(a[0,0])**2-9,abs(b[0,0])**2-9,
                             abs(a[0,1])**2-abs(b[0,1])**2])/9

        def margin(x):
            return x[-1]+np.array([x[1],-x[1],x[3],-x[3]])

        trials = []
        for w,z,(d,e) in itertools.product((-2.,0.,2.),(-2.,0.,2.),
                                            ((0.,0.),(.8,-.8),(-.8,.8))):
            start=[w,d,z,e,max(abs(d),abs(e))]
            opt=minimize(lambda x:x[-1], start,method="SLSQP",
                         bounds=[(-2*np.pi,2*np.pi),(-np.pi,np.pi)]*2+[(0,np.pi)],
                         constraints=[dict(type="eq",fun=equality),dict(type="ineq",fun=margin)],
                         options=dict(maxiter=120,ftol=1e-12))
            eq = float(max(abs(equality(opt.x))))
            good = bool(eq < 1e-9 and min(margin(opt.x))>=-1e-9)
            trials.append(dict(parameters=opt.x.tolist(),error=eq,verified=good,status=bool(opt.success)))
        good = [t for t in trials if t["verified"]]
        best = min(good,key=lambda t:t["parameters"][-1]) if good else None
        if best:
            ma,mb = direct(best["parameters"])
            for mm in (ma,mb):
                np.testing.assert_allclose(np.linalg.svd(mm,compute_uv=False),masses[::-1],atol=1e-9)
            best["emu_meV"] = float(abs(ma[0,1]))
        rows.append(dict(delta_deg=k["delta_deg"],m1_meV=m,
                         best_displacement_deg=None if not best else float(np.degrees(best["parameters"][-1])),
                         verified_count=len(good),best=best,trials=trials))
print(json.dumps(rows,indent=2))
