"""Reconstruct Majorana entry magnitudes for the exact common-input model points."""
import json
import math
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(root / "2026-12-11-iter204/independent_audit.py"))
data = json.loads((root / "2026-12-11-iter289/output-charged-curve.txt")
                  .read_text(encoding="utf-8-sig"))
pairs = ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
labels = ("ee","e_mu","e_tau","mu_mu","mu_tau","tau_tau")
rows = []
for line in data["rows"]:
    if not line["pair"]:
        continue
    classes = {102:[],120:[]}
    for trial in line["trials"]:
        if not trial["verified"]:
            continue
        idx = trial["alignment"]
        p = np.array([trial["physical"]])
        _, _, charged, _ = A["SHARED"]["blocks"](p,trial["operator"])
        r, alpha = p[0,5:]
        h = 6*(1+r)/np.sqrt(r)-8*np.cos(alpha)
        eps = 8/(h+np.sqrt(h*h-400))
        a = np.array([0,1,-1])
        b = np.array([1,0,2]) if idx == 102 else np.array([1,2,0])
        u, _, _ = A["takagi_by_hermitian_eigensystem"](np.outer(a,a)+eps*np.exp(1j*alpha)*np.outer(b,b))
        u[:2] = np.linalg.svd(charged[0])[0][:,::-1].conj().T @ u[:2]
        masses = math.sqrt(line["atmospheric_eV2"])*1000*np.array([0,np.sqrt(r),1])
        effective = (u*masses[None,:]) @ u.T
        np.testing.assert_allclose(np.linalg.norm(effective),np.linalg.norm(masses),atol=1e-10)
        assert abs(abs(effective[0,0])-3)<1e-9
        classes[idx].append([abs(effective[i,j]) for i,j in pairs])
    diff = np.array(classes[102])[:,None,:]-np.array(classes[120])[None,:,:]
    rows.append({"r":line["r"],"e_mu_moduli_meV":{idx:[c[1] for c in values]
        for idx,values in classes.items()},"moduli_difference_102_minus_120_meV":{
        name:[float(diff[:,:,i].min()),float(diff[:,:,i].max())] for i,name in enumerate(labels)}})
print(json.dumps(rows,indent=2))
