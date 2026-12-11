"""Interval quadratic screen for the normalized 29-class operator catalogue.

Iteration 212 / probe 251. This applies only to the iter198 CKM/quark input
box and Q in [10.25, 10.91]. It reports algebraic shape pruning, not a
phenomenological exclusion. The retained iter206 witnesses are independently
reconstructed as positive controls.
"""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
INV = runpy.run_path(str(ROOT / "experiments/2026-12-11-iter198/inverse_factor.py"))
Q206 = runpy.run_path(str(ROOT / "experiments/2026-12-11-iter206/condition_q.py"))
CATALOGUE = json.loads((ROOT / "experiments/2026-12-10-iter180/output-catalogue.txt").read_text())
OLD206 = json.loads((ROOT / "experiments/2026-12-11-iter206/output-conditioned.txt").read_text())
QMIN, QMAX = 10.25, 10.91
PAD = 1e-12
SAMPLE_N = 25000


def s2_corners(up_left):
    ckm = up_left.conj().T
    a, b = ckm[:, 0].imag, ckm[:, 1].real
    system = np.array([[a[0]**2-b[0]**2, -2*a[0]*b[0]],
                       [b[2]**2-a[2]**2, 2*a[2]*b[2]]])
    td_coefficient = a[2]**2+b[2]**2
    rows = []
    for k, ratio in product((INV["LOW"][0], INV["HIGH"][0]),
                            (INV["LOW"][1], INV["HIGH"][1])):
        td2 = td_coefficient*ratio**2/(1+ratio**2)
        s2, _ = np.linalg.solve(system, np.array([k*k-b[0]**2, td2-a[2]**2]))
        rows.append((float(k), float(ratio), float(s2)))
    return rows


def h_bounds(signs):
    left = INV["up_rotation"](signs)
    corners = s2_corners(left)
    s2max_raw = max(row[2] for row in corners)
    s2max = min(1.0, s2max_raw+PAD)
    rdmin, rdmax = float(INV["LOW"][2]), float(INV["HIGH"][2])
    # H11 = r_d² + s²(1-r_d²), increasing in both arguments on the valid box.
    h11max_raw = rdmax**2+s2max*(1-rdmax**2)
    h11max = min(1.0, h11max_raw+PAD)
    return {"signs": list(signs), "s2_corners": [list(row) for row in corners],
            "s2_max_padded": float(s2max), "r_d_min": rdmin, "r_d_max": rdmax,
            "H11_max_raw": float(h11max_raw), "H11_max_padded": float(h11max)}, left


def sample_h(signs, seed, operators, h11_bound):
    left = INV["up_rotation"](signs)
    rng = np.random.default_rng(seed)
    dims = INV["LOW"]+(INV["HIGH"]-INV["LOW"])*rng.random((SAMPLE_N,7))
    k, ratio, rd = dims[:,0], dims[:,1], dims[:,2]
    ckm = left.conj().T
    a, b = ckm[:,0].imag, ckm[:,1].real
    system = np.array([[a[0]**2-b[0]**2, -2*a[0]*b[0]],
                       [b[2]**2-a[2]**2, 2*a[2]*b[2]]])
    td2 = (a[2]**2+b[2]**2)*ratio**2/(1+ratio**2)
    s2, cross = np.linalg.solve(system, np.stack((k*k-b[0]**2, td2-a[2]**2)))
    geometry = (s2>0)&(s2<1)&(cross**2<=s2*(1-s2))
    h11 = rd**2+s2*(1-rd**2)
    h22 = s2*rd**2+(1-s2)
    q_random = QMIN+(QMAX-QMIN)*rng.random(SAMPLE_N)
    # Include every (k,R_CKM,r_d,Q) boundary combination as a deterministic check.
    boundaries = []
    for bits in product((0,1), repeat=4):
        row = []
        for col, bit in zip((0,1,2),bits[:3]):
            row.append(float((INV["LOW"] if bit==0 else INV["HIGH"])[col]))
        row.append(QMIN if bits[3]==0 else QMAX)
        boundaries.append(row)
    bd = np.asarray(boundaries)
    bk, bratio, brd, bq = bd.T
    btd2 = (a[2]**2+b[2]**2)*bratio**2/(1+bratio**2)
    bs2, bcross = np.linalg.solve(system, np.stack((bk*bk-b[0]**2,btd2-a[2]**2)))
    bgeometry = (bs2>0)&(bs2<1)&(bcross**2<=bs2*(1-bs2))
    bh11 = brd**2+bs2*(1-brd**2)
    bh22 = bs2*brd**2+(1-bs2)
    quadratic_checks=[]
    for op in operators:
        cx,cy,cz=map(float,op)
        cupper=cz**2*h11_bound+cy**2-cy*cz*QMIN+PAD
        c_random=cz**2*h11+cy**2*h22-cy*cz*(q_random+rd**2/q_random)
        c_boundary=cz**2*bh11+cy**2*bh22-cy*cz*(bq+brd**2/bq)
        cmax_random=float(c_random[geometry].max())
        cmax_boundary=float(c_boundary[bgeometry].max())
        violation=max(0.0,cmax_random-cupper,cmax_boundary-cupper)
        assert violation<1e-10
        quadratic_checks.append({"operator":list(map(float,op)),
                                 "C_upper_padded":float(cupper),
                                 "sampled_C_max":cmax_random,
                                 "boundary_C_max":cmax_boundary,
                                 "upper_bound_violation":float(violation)})
    return {"draws": SAMPLE_N, "geometry_valid_random": int(geometry.sum()),
            "random_H11_max": float(h11[geometry].max()),
            "random_H22_max": float(h22[geometry].max()),
            "boundary_points": int(len(bd)), "geometry_valid_boundary": int(bgeometry.sum()),
            "boundary_H11_max": float(bh11[bgeometry].max()),
            "boundary_H22_max": float(bh22[bgeometry].max()),
            "constant_term_checks":quadratic_checks}


def q_trace_interval(operator, hinfo):
    cx, cy, cz = map(float,operator)
    rdlo, rdhi = hinfo["r_d_min"],hinfo["r_d_max"]
    h11lo, h11hi = rdlo**2,hinfo["H11_max_padded"]
    # At t=0, T = Q+r_d²/Q = ((cz²-cy²) H11 + cy²(1+r_d²))/(cy cz).
    candidates=[]
    for h11,rd in product((h11lo,h11hi),(rdlo,rdhi)):
        t=((cz**2-cy**2)*h11+cy**2*(1+rd**2))/(cy*cz)
        candidates.append(float(t))
    tlo,thi=min(candidates)-PAD,max(candidates)+PAD
    rlo,rhi=rdlo**2,rdhi**2
    def roots(t,r):
        disc=t*t-4*r
        return None if disc<0 else ((t-np.sqrt(disc))/2,(t+np.sqrt(disc))/2)
    corners=[roots(t,r) for t,r in product((tlo,thi),(rlo,rhi))]
    if any(pair is None for pair in corners):
        return {"T_interval_padded": [tlo,thi], "Q_roots_interval": None,
                "intersects_registered_Q": None, "status": "inconclusive_real_root_enclosure"}
    smalllo=min(pair[0] for pair in corners)-PAD
    smallhi=max(pair[0] for pair in corners)+PAD
    biglo=min(pair[1] for pair in corners)-PAD
    bighi=max(pair[1] for pair in corners)+PAD
    intersects=not (smallhi<QMIN or smalllo>QMAX) or not (bighi<QMIN or biglo>QMAX)
    return {"T_interval_padded": [tlo,thi],
            "Q_roots_interval": [[max(0.0,smalllo),smallhi],[biglo,bighi]],
            "intersects_registered_Q": bool(intersects),
            "status": "possible" if intersects else "excluded_by_trace_interval"}


def witness_controls():
    controls=[]
    for component in OLD206:
        left=INV["up_rotation"](component["signs"])
        alignment=int(component["alignment"]=="120")
        rows=[]
        for half in (0,1):
            witness=min((r for r in component["runs"] if r["valid"] and r["half"]==half),
                        key=lambda r:r["gate"])
            qinputs=np.asarray(witness["conditioned_inputs"],dtype=float)
            q=qinputs[4]
            physical=np.asarray(witness["physical_inputs"],dtype=float)
            expected_z=physical[1]
            recovered,real=Q206["roots"](qinputs[None,:],left,component["mirror"],component["operator"])
            root_gap=float(np.min(abs(recovered[0]-expected_z)))
            assert real[0] and root_gap<1e-10
            forward=qinputs.copy(); forward[4]=expected_z
            unit=(forward-INV["LOW"])/(INV["HIGH"]-INV["LOW"])
            gate,model,values=INV["evaluate"](unit[None,:],left,alignment,component["mirror"],component["operator"])
            q_forward=float(values[0,9])
            b_over_m=float(model[0,2])
            assert abs(q_forward-q)<1e-10 and b_over_m<=2 and gate[0]<1
            rows.append({"half":half,"seed":witness["seed"],"root_index":witness["root"],
                         "gate":witness["gate"],"Q_input":float(q),"Q_forward":q_forward,
                         "z_root_gap":root_gap,"B_over_M":b_over_m,
                         "delta_degrees":witness["lepton"][0]})
        controls.append({"operator":component["operator"],"alignment":component["alignment"],
                         "signs":component["signs"],"mirror":component["mirror"],
                         "verified_half_witnesses":rows})
    return controls


def main():
    operators=[row["clebsches"] for row in CATALOGUE["results"]]
    signs_rows=[]
    for signs in product((1,-1),repeat=2):
        hinfo,_=h_bounds(signs)
        checks=sample_h(signs,21200+(signs[0]==-1)*2+(signs[1]==-1),operators,
                        hinfo["H11_max_padded"])
        assert checks["random_H11_max"]<=hinfo["H11_max_padded"]
        assert checks["boundary_H11_max"]<=hinfo["H11_max_padded"]
        signs_rows.append({**hinfo,"validation":checks})

    class_rows=[]
    for row in CATALOGUE["results"]:
        op=list(map(float,row["clebsches"]))
        cx,cy,cz=op
        class_signs=[]
        for signs_row in signs_rows:
            h11max=signs_row["H11_max_padded"]
            # Drop the additional negative term -cy*cz*r_d²/Q to obtain an upper bound.
            c_upper_raw=cz**2*h11max+cy**2-cy*cz*QMIN
            c_upper=c_upper_raw+PAD
            neg=bool(c_upper<0)
            difference=cx-cy
            if abs(difference)<1e-14:
                root_result={"kind":"t=0_trace","status":"see_trace_enclosure"}
            elif neg:
                root_result={"kind":"opposite_sign_roots",
                             "positive_z_requires_t_sign":"positive" if difference>0 else "negative",
                             "shape_pruned_t_sign":"negative" if difference>0 else "positive",
                             "status":"one_root_sign_pruned_in_registered_box"}
            else:
                root_result={"kind":"quadratic_signs_not_certified",
                             "positive_z_requires_t_sign":"positive" if difference>0 else "negative",
                             "status":"inconclusive_no_global_root_sign_pruning"}
            class_signs.append({"signs":signs_row["signs"],
                                "H11_max":h11max,"constant_upper_raw":float(c_upper_raw),
                                "constant_upper_padded":float(c_upper),
                                "constant_certified_negative":neg,"root_analysis":root_result})
        traces=(q_trace_interval(op,signs_rows[i]) for i in range(4)) if abs(cx-cy)<1e-14 else None
        trace_results=list(traces) if traces is not None else None
        class_rows.append({"operator":op,"cx_minus_cy":cx-cy,
                           "registered_Q_band":[QMIN,QMAX],
                           "per_sign":class_signs,"t_zero_trace_per_sign":trace_results})

    out={"iteration":212,"probe":251,
         "scope":"29 normalized Clebsch classes; iter198 signed CKM/quark input box; Q in [10.25,10.91].",
         "method":"For cx!=cy, bound the quadratic constant above by cz^2 H11_max+cy^2-cy*cz*Q_min. A strictly negative upper bound forces opposite-sign roots; z=(cx-cy)/t selects the only possible root sign. For cx=cy, enclose Q+r_d^2/Q from the t=0 trace.",
         "outward_padding":PAD,"signed_box_enclosures":signs_rows,
         "class_root_results":class_rows,"iter206_positive_controls":witness_controls(),
         "summary":{"classes":len(class_rows),
                    "classes_pruned_one_root_all_signs":sum(all(s["constant_certified_negative"] for s in r["per_sign"]) for r in class_rows if abs(r["cx_minus_cy"])>1e-14),
                    "cx_equals_cy":sum(abs(r["cx_minus_cy"])<1e-14 for r in class_rows),
                    "positive_control_witnesses":sum(len(c["verified_half_witnesses"]) for c in witness_controls())}}
    path=Path(__file__).with_name("output-interval-quadratics.json")
    path.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(path)


if __name__=="__main__":
    main()
