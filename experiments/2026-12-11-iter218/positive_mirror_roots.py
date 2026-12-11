"""Conservative root/t intervals for the remaining positive-mirror classes.

Iteration 218 / probe 257. Results are restricted to the iter198 signed CKM
box, Q in [10.25,10.91], positive-cosine mirror, and z in [0.13,0.42].
Overlapping interval enclosures are reported as inconclusive, never as proof
of a feasible root. Iter211 feasible points are forward-recomputed controls.
"""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT=Path(__file__).resolve().parents[2]
PREV=runpy.run_path(str(ROOT/"experiments/2026-12-11-iter212/interval_quadratics.py"))
INV=PREV["INV"]
Q206=PREV["Q206"]
CAT=json.loads((ROOT/"experiments/2026-12-10-iter180/output-catalogue.txt").read_text())
ITER211=json.loads((ROOT/"experiments/2026-12-11-iter211/results.json").read_text())
QMIN,QMAX=10.25,10.91
ZMIN,ZMAX=float(INV["LOW"][4]),float(INV["HIGH"][4])
PAD=1e-12
SAMPLE_N=25000
TARGETS=[(3.0,4.5,1/6),(3.0,6.0,1/6),(4.5,9.0,1/6)]


def interval_roots(operator,hinfo):
    cx,cy,cz=map(float,operator)
    rdlo,rdhi=hinfo["r_d_min"],hinfo["r_d_max"]
    s2max=hinfo["s2_max_padded"]
    smax=min(1.0,s2max*(1-rdlo**2)+PAD)
    h11lo=max(0.0,rdlo**2-PAD)
    h11hi=hinfo["H11_max_padded"]
    h22lo=max(0.0,1-smax-PAD)
    h22hi=1.0
    # Positive mirror: 0 <= Re(H12) <= sqrt(s²(1-s²))*(1-r_d²).
    h12hi=np.sqrt(max(0.0,s2max*(1-s2max)))*(1-rdlo**2)+PAD
    fmin=QMIN+rdlo**2/QMIN
    fmax=QMAX+rdhi**2/QMAX
    alo,ahi=h11lo,h11hi
    blo,bhi=0.0,2*cy*h12hi
    clo=cz**2*h11lo+cy**2*h22lo-cy*cz*fmax-PAD
    chi=cz**2*h11hi+cy**2*h22hi-cy*cz*fmin+PAD
    ac=[alo*clo,alo*chi,ahi*clo,ahi*chi]
    disc_lo=blo**2-4*max(ac)-PAD
    disc_hi=bhi**2-4*min(ac)+PAD
    if disc_hi<0:
        return {"coefficient_intervals":{"A":[alo,ahi],"B":[blo,bhi],"C":[clo,chi]},
                "discriminant_interval":[disc_lo,disc_hi],"root_intervals":None,
                "status":"no_real_root_certified"}
    sqrtlo=np.sqrt(max(0.0,disc_lo))
    sqrthi=np.sqrt(max(0.0,disc_hi))
    denomlo,denomhi=2*alo,2*ahi
    minus_num=( -bhi-sqrthi, -blo-sqrtlo )
    # This numerator is nonpositive throughout the enclosure.
    minus=(minus_num[0]/denomlo-PAD,minus_num[1]/denomhi+PAD)
    plus_num=(sqrtlo-bhi,sqrthi-blo)
    plus_candidates=[plus_num[0]/denomlo,plus_num[0]/denomhi,
                     plus_num[1]/denomlo,plus_num[1]/denomhi]
    plus=(min(plus_candidates)-PAD,max(plus_candidates)+PAD)
    required=sorted(((cx-cy)/ZMIN,(cx-cy)/ZMAX))
    roots=[]
    for label,interval in (("minus",minus),("plus",plus)):
        overlaps=not (interval[1]<required[0] or interval[0]>required[1])
        roots.append({"root_label":label,"t_interval":list(map(float,interval)),
                      "required_t_from_z_interval":list(map(float,required)),
                      "overlaps_required_t":bool(overlaps),
                      "status":"inconclusive_interval_overlap" if overlaps else "root_excluded_by_z_bound"})
    return {"coefficient_intervals":{"A":[alo,ahi],"B":[blo,bhi],"C":[clo,chi]},
            "discriminant_interval":[float(disc_lo),float(disc_hi)],
            "root_intervals":roots,"status":"interval_roots_enclosed"}


def exact_sample_check(operator,signs,seed):
    left=INV["up_rotation"](signs)
    rng=np.random.default_rng(seed)
    low,high=Q206["LOW"],Q206["HIGH"]
    physical=low+(high-low)*rng.random((SAMPLE_N,7))
    # Boundary witnesses for k, R_CKM, r_d, and Q; other coordinates do not
    # enter the quadratic, and z is checked against its full original interval.
    boundary=[]
    for bits in product((0,1),repeat=4):
        row=np.array((low+high)*0.0)
        for col,bit in zip((0,1,2,4),bits):
            row[col]=(low if bit==0 else high)[col]
        row[3]=(low[3]+high[3])/2
        row[5]=low[5]
        row[6]=0.0
        boundary.append(row)
    boundary=np.asarray(boundary)
    physical=np.vstack((physical,boundary))
    z_roots,geom=Q206["roots"](physical,left,1,operator)
    branches=[]
    for b in (0,1):
        z=z_roots[:,b]
        candidate=geom&(z>=ZMIN)&(z<=ZMAX)
        indices=np.flatnonzero(candidate)
        details={"root_index":b,"geometry_valid_count":int(geom.sum()),
                 "within_z_count":int(candidate.sum()),"random_within_z_count":int((candidate[:SAMPLE_N]).sum()),
                 "boundary_within_z_count":int(candidate[SAMPLE_N:].sum()),
                 "z_min":float(z[candidate].min()) if candidate.any() else None,
                 "z_max":float(z[candidate].max()) if candidate.any() else None,
                 "forward_checked_count":0,"passes_B_over_M_cap_count":0,
                 "best_gate":None}
        if len(indices):
            forward=physical[indices].copy()
            q=forward[:,4].copy()
            forward[:,4]=z[indices]
            units=(forward-INV["LOW"])/(INV["HIGH"]-INV["LOW"])
            gate,model,values=INV["evaluate"](units,left,0,1,operator)
            np.testing.assert_allclose(values[:,9],q,atol=1e-10,rtol=0)
            cap=model[:,2]<=2
            details["forward_checked_count"]=int(len(indices))
            details["passes_B_over_M_cap_count"]=int(cap.sum())
            details["best_gate"]=float(gate[cap].min()) if cap.any() else None
            details["minimum_B_over_M"]=float(model[cap,2].min()) if cap.any() else None
        branches.append(details)
    return {"random_draws":SAMPLE_N,"boundary_points":len(boundary)-SAMPLE_N,
            "root_branches":branches}


def validate_known_witnesses():
    checked=[]
    for component in ITER211["components"]:
        if list(component["operator"])!=[3,4.5,1/6]:
            continue
        left=INV["up_rotation"](component["signs"])
        for case in component["cases"]:
            if case["cap_degrees"]!=0:
                continue
            witness=next((x for x in case["half_reach"] if x["feasible"]),None)
            if witness is None:
                continue
            unit=np.asarray(witness["unit_coordinates"][:7],dtype=float)[None,:]
            rank,gate,model,lepton,valid=Q206["evaluate"](
                unit,left,component,component["root"],case["half"],None)
            np.testing.assert_allclose([gate[0],model[0,1],lepton[0,0],lepton[0,1]],
                                       [witness["gate"],witness["physical_inputs"][1],
                                        witness["delta_deg"],witness["m_bb_meV"]],
                                       rtol=0,atol=1e-8)
            inputs=Q206["LOW"]+(Q206["HIGH"]-Q206["LOW"])*unit[0]
            q=float(inputs[4]); z=float(model[0,1]); t=(component["operator"][0]-component["operator"][1])/z
            roots,real=Q206["roots"](inputs[None,:],left,component["mirror"],component["operator"])
            gap=float(np.min(abs(roots[0]-z)))
            assert real[0] and gap<1e-10 and ZMIN<=z<=ZMAX and model[0,2]<=2 and gate[0]<=1
            checked.append({"alignment":component["alignment"],"signs":component["signs"],
                            "mirror":component["mirror"],"root_index":component["root"],
                            "half":case["half"],"gate":float(gate[0]),"Q":q,
                            "z":z,"t":t,"B_over_M":float(model[0,2]),
                            "delta_degrees":float(lepton[0,0]),"mee_meV":float(lepton[0,1]),
                            "quadratic_root_gap":gap,"valid":bool(valid[0])})
    return checked


def main():
    all_classes=[]
    for operator in TARGETS:
        class_signs=[]
        for signs in product((1,-1),repeat=2):
            hinfo,_=PREV["h_bounds"](signs)
            enclosure=interval_roots(operator,hinfo)
            check=exact_sample_check(operator,signs,21800+(signs[0]==-1)*2+(signs[1]==-1))
            class_signs.append({"signs":list(signs),"interval_enclosure":enclosure,
                                "sample_boundary_validation":check})
        all_classes.append({"operator":list(operator),"per_sign":class_signs})
    controls=validate_known_witnesses()
    out={"iteration":218,"probe":257,
         "scope":"Three iter212-inconclusive classes; positive mirror only; all four signed CKM boxes; Q in [10.25,10.91]; z in [0.13,0.42].",
         "method":"Bound A=H11, B=2cy Re(H12), and C by outward-padded intervals; enclose the quadratic roots t± and compare against [(cx−cy)/z] over the registered z interval. Overlap is inconclusive, not a feasibility claim.",
         "padding":PAD,"classes":all_classes,
         "iter211_known_positive_mirror_witnesses":controls,
         "summary":{"classes":len(all_classes),
                    "sign_branch_root_interval_statuses":{status:sum(root["status"]==status for c in all_classes for s in c["per_sign"] for root in (s["interval_enclosure"].get("root_intervals") or [])) for status in ("root_excluded_by_z_bound","inconclusive_interval_overlap")},
                    "known_witnesses_revalidated":len(controls)}}
    path=Path(__file__).with_name("output-positive-mirror-roots.json")
    path.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(path)


if __name__=="__main__":
    main()
