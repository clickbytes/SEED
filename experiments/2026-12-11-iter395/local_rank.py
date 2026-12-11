import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
cases={r["target"]["delta_deg"]:r for r in p["cases"]}
prior=p["p"]["read"](369,"output-free-phase.txt")
rows=[]
for row in prior:
    k=cases[row["delta_deg"]]["target"]
    m=row["m1_meV"]
    mass=np.sqrt(m*m+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
    coeff=[(u*mass[None,:])[:,None,:]*u[None,:,:] for u in p["archived_matrices"](cases[k["delta_deg"]]).values()]
    meta=dict(phase=k["delta_deg"],m1_meV=m)
    if not row["best"]:
        rows.append(meta)
        continue
    mods,sings=[],[]
    for i,c in enumerate(coeff):
        x=np.array(row["best"]["parameters"][2*i:2*i+2])

        def direct(x):
            return c@np.exp(1j*np.r_[x,0.])

        def obs(x):
            return abs(direct(x)[0,:2])**2

        A=direct(x)
        np.testing.assert_allclose(np.linalg.svd(A,compute_uv=False),mass[::-1],atol=1e-10)
        mods.append(abs(A[np.triu_indices(3)]))
        runs=[]
        for h in (1e-4,5e-5):
            jac=np.column_stack([(obs(x+d)-obs(x-d))/(2*h) for d in h*np.eye(2)])
            runs.append(np.linalg.svd(jac,compute_uv=False).tolist())
        sings.append(runs)
    diff=np.array(mods[0])-np.array(mods[1])
    assert max(abs(diff[:2]))<1e-8
    rows.append(meta|dict(moduli_102_minus_120_meV=diff.tolist(),phase_jac_singular_values=sings))
print(json.dumps(rows,indent=2))
