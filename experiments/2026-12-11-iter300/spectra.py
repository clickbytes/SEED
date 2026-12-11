"""Determine shared-factor mass invariants and test the internal scale direction."""
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
S = runpy.run_path(str(ROOT / "2026-12-11-iter196/shared_factor.py"))
INV = runpy.run_path(str(ROOT / "2026-12-11-iter198/inverse_factor.py"))
source = json.loads((ROOT / "2026-12-11-iter292/output-quark-pair.txt")
                    .read_text(encoding="utf-8-sig"))
op = [3.,4.5,1/6]
C = abs(op[1]*op[2])


def spectra(point):
    _, D, E, _ = S["blocks"](point[None,:],op)
    ms, md = np.linalg.svd(D[0],compute_uv=False)
    mu, me = np.linalg.svd(E[0],compute_uv=False)
    rd, Q = md/ms, (md/ms)*(mu/me)
    observed = np.array([mu/ms, me/md, (mu*mu+me*me)/(ms*ms+md*md), (mu*me)/(ms*md)])
    predicted = np.array([np.sqrt(C*Q),np.sqrt(C/Q),C*Q*(1+(rd/Q)**2)/(1+rd**2),C])
    np.testing.assert_allclose(observed,predicted,atol=1e-12,rtol=0)
    return np.r_[rd,Q,ms,observed]


def audit(point, signs, alignment):
    physical = np.array(point)
    result = spectra(physical)
    left = INV["up_rotation"](signs)

    def full_constraints(p):
        x = S["evaluate"](p[None,:],alignment,left,op)[0]
        return np.log(x[[7,15,8,9,10,11,12]])

    outputs = []
    for h in (1e-5,1e-6):
        steps = np.eye(7)[:5]*h
        jac = np.column_stack([(np.log(spectra(physical+s))-np.log(spectra(physical-s)))/(2*h)
                               for s in steps])
        gate = jac[:2,:]
        _, _, vh = np.linalg.svd(gate,full_matrices=True)
        kernel = vh[2:,:]
        complete = np.column_stack([(full_constraints(physical+s)-full_constraints(physical-s))/(2*h)
                                    for s in steps])
        _, _, quark_vh = np.linalg.svd(complete[:4,:],full_matrices=True)
        outputs.append({"step":h,"gate_singular_values":np.linalg.svd(gate,compute_uv=False).tolist(),
                        "with_scale_singular_values":np.linalg.svd(jac[:3,:],compute_uv=False).tolist(),
                        "invariant_tangent_norms":np.linalg.norm(jac[3:,:]@kernel.T,axis=1).tolist(),
                        "ungated_internal_scale_tangent_norm":float(np.linalg.norm(jac[2,:]@kernel.T)),
                        "quark_only_svd":np.linalg.svd(complete[:4,:],compute_uv=False).tolist(),
                        "scale_tangent_after_fixing_quark_only":float(np.linalg.norm(jac[2,:]@quark_vh[4:,:].T)),
                        "quark_with_lepton_angles_svd":np.linalg.svd(complete,compute_uv=False).tolist()})
    return {"values":result.tolist(),"ranks":outputs}


rows = []
for seed in source["saved"]+source["fits"]:
    if seed["r"] != .0297 or not seed["verified_pair"]:
        continue
    records = [audit(row["physical"],seed["signs"],a) for a,row in enumerate(seed["replay"])]
    rows.append({"method":seed["method"],"signs":seed["signs"],"points":records,
                 "differences_102_minus_120":(np.array(records[0]["values"])-records[1]["values"]).tolist()})
assert len(rows)==3
print(json.dumps({"order":["down_ratio","Q","normalized_ys","ymu_over_ys","ye_over_yd","trace_ratio",
                           "determinant_ratio"],"results":rows},indent=2))
