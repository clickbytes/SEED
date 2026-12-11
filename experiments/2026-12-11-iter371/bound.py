import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p = runpy.run_path(str(root / "2026-12-11-iter365/lift.py"))
rng = np.random.default_rng(371)
rows = []
for row in p["cases"]:
    k = row["target"]
    masses = np.sqrt(1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
    coeff = np.array([u[0,:]*u[1,:] for u in p["archived_matrices"](row).values()])
    base = abs(coeff @ masses)
    gap = base[1]-base[0]
    weights = np.sum(abs(coeff),axis=0)
    for cap in globals().get("caps",(1.,3.,5.)):
        hi = np.sqrt(masses*masses+cap*cap)
        # Triangle inequality for each matrix element and its absolute value.
        isotropic = float(weights[0]*cap+weights[1:]@(hi[1:]-masses[1:]))
        for deg in globals().get("angles",(5.,15.,30.)):
            angle = np.deg2rad(deg)
            chord = float(2*hi[1]*weights[1]*np.sin(angle/2))
            lower = float(gap-isotropic-chord)
            m = rng.uniform(0,cap,(1024,1))
            spectrum = np.sqrt(masses**2+m*m)
            phases = np.column_stack((rng.uniform(-np.pi,np.pi,(1024,2)),
                                      rng.uniform(-angle,angle,(1024,2))))
            factors = np.stack((np.exp(1j*phases[:,:2]),np.exp(1j*phases[:,2:]),
                                np.ones((1024,2))),axis=-1)
            observed = abs(np.einsum("ni,nai,ai->na",spectrum,factors,coeff))
            assert np.min(observed[:,1]-observed[:,0])>=lower-1e-10
            rows.append(dict(phase=k["delta_deg"],m1_cap_meV=cap,max_shift_deg=deg,
                original_gap_meV=float(gap),mass_only_cost_meV=isotropic,phase_cost_meV=chord,
                lower_bound_meV=lower,observed_min_meV=float(np.min(observed[:,1]-observed[:,0]))))
print(json.dumps(rows,indent=2))
