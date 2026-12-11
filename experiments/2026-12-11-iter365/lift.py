import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter310/signed_majorana.py"))
prior305 = p["read"](305,"output-reactor.txt")
cases = [next(r for r in prior305 if r["reactor_sin2"]==.02157)["crossings"][0],
         next(r for r in p["read"](325,"output-extended.txt")
              if r.get("target",{}).get("delta_deg")==257.5)]
rows = []
def archived_matrices(row):
    k = row["target"]
    mats = {}
    for a in (102,120):
        trial = min((q for q in row["trials"] if q["alignment"]==a and q["verified"]
                    and q["orientation"]==1 and q["signs"]==[1,-1]),key=lambda q:q["loss"])
        mats[a] = p["compute"](trial,k["delta_deg"],k["atmospheric_eV2"],
                               include_matrix=True)["oriented_pmns"]
    return mats


for row in cases:
    k = row["target"]
    mats = archived_matrices(row)
    for m in (.1,.5,1.,3.,5.):
        masses = np.sqrt(m*m+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
        classes = {}
        for a,u in mats.items():
            rank2 = (u[:,1:]*masses[None,1:])@u[:,1:].T
            lift = m*np.outer(u[:,0],u[:,0])
            A,B = rank2[0,0],lift[0,0]
            cos = (9-abs(A)**2-abs(B)**2)/(2*abs(A*B))
            solutions = []
            if abs(cos)<=1:
                for sign in (-1,1):
                    phase = sign*np.arccos(cos)-np.angle(A.conjugate()*B)
                    full = rank2 + np.exp(1j*phase)*lift
                    assert abs(abs(full[0,0])-3)<1e-10
                    np.testing.assert_allclose(np.linalg.svd(full,compute_uv=False),masses[::-1],atol=1e-10)
                    solutions.append(float(abs(full[0,1])))
            classes[a] = solutions
        gap = min((abs(a-b) for a in classes[102] for b in classes[120]),default=None)
        rows.append(dict(delta_deg=k["delta_deg"],m1_meV=m,emu_meV=classes,min_gap_meV=gap))
print(json.dumps(rows,indent=2))
