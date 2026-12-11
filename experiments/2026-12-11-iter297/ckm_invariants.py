"""Replay held-out-looking CKM invariants from only two fitted coordinates."""
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
INV = runpy.run_path(str(ROOT / "2026-12-11-iter198/inverse_factor.py"))
SHARED = INV["SHARED"]
source = json.loads((ROOT / "2026-12-11-iter292/output-quark-pair.txt")
                    .read_text(encoding="utf-8-sig"))


def quantities(V):
    a, b = abs(V[0,1]), abs(V[2,0]/V[2,1])
    J = (V[0,0]*V[1,1]*V[0,1].conjugate()*V[1,0].conjugate()).imag
    phase = np.angle(-V[2,2]*V[2,1].conjugate()/(V[1,2]*V[1,1].conjugate()),deg=True)
    return np.array([a,b,abs(J),abs(V[1,1]),phase])


def reconstruct(k, ratio, left):
    up = left.conj().T
    a,b = up[:,0].imag,up[:,1].real
    coeff = np.array([[a[0]**2-b[0]**2,-2*a[0]*b[0]],
                      [b[2]**2-a[2]**2,2*a[2]*b[2]]])
    td2 = (a[2]**2+b[2]**2)*ratio**2/(1+ratio**2)
    p,x = np.linalg.solve(coeff,np.array([k*k-b[0]**2, td2-a[2]**2]))
    assert 0 < p < 1 and x*x < p*(1-p)
    s,c = np.sqrt(p),np.sqrt(1-p)
    sin = x/(s*c)
    phase = np.sqrt(1-sin*sin)+1j*sin
    Ud = np.eye(3,dtype=complex)
    Ud[:2,:2] = [[c,s*phase],[-s*phase.conjugate(),c]]
    sum_sq = a[2]**2+b[2]**2
    coordinate_jac = np.array([coeff[0]/(2*k), coeff[1]*sum_sq/(2*ratio*(sum_sq-td2)**2)])
    return np.array([p,x]), quantities(up@Ud), coordinate_jac


def direct(p, op, left):
    down = SHARED["blocks"](np.array([p]),op)[1]
    D = np.eye(3,dtype=complex)
    D[:2,:2] = np.linalg.svd(down[0])[0][:,::-1]
    return quantities(left.conj().T@D)


rows = []
for seed in source["saved"]+source["fits"]:
    if seed["r"] != .0297 or not seed["verified_pair"]:
        continue
    left = INV["up_rotation"](seed["signs"])
    op = [3,4.5,1/6]
    records = []
    for alignment, saved in zip((102,120),seed["replay"]):
        x = direct(saved["physical"],op,left)
        orbit, derived, coordinate_jac = reconstruct(*x[:2],left)
        err = max(abs(x-derived))
        assert err < 1e-8
        jac = []
        for h in (1e-5,1e-6):
            perturbations = np.eye(2)*h
            derivatives = [(reconstruct(*(x[:2]+e),left)[1]-reconstruct(*(x[:2]-e),left)[1])/(2*h)
                           for e in perturbations]
            J = np.asarray(derivatives).T
            jac.append({"h":h,"jacobian_direct_conditioned":J.tolist(),
                        "svd":np.linalg.svd(J,compute_uv=False).tolist()})
        records.append({"alignment":alignment,"direct":x.tolist(),"derived":derived.tolist(),
                        "mixing_chart":orbit.tolist(),"max_residual":float(err),"jacobians":jac,
                        "conditioning_jacobian":coordinate_jac.tolist(),
                        "conditioning_svd":np.linalg.svd(coordinate_jac,compute_uv=False).tolist()})
    rows.append({"method":seed["method"],"signs":seed["signs"],
                 "differences_102_minus_120":(np.array(records[0]["direct"])-records[1]["direct"]).tolist(),
                 "records":records})
assert len(rows) == 3
print(json.dumps({"quantity_order":["Vus","Vtd_over_Vts","Jarlskog_abs","Vcs","beta_s_deg"],
                  "results":rows}, indent=2))
