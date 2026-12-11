"""Catalogue-wide alignment-120 scan for the iter219 fixed triplet."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
Q=runpy.run_path(str(ROOT/"experiments/2026-12-11-iter206/condition_q.py"))
INV=Q["INVERSE"]
OPS=runpy.run_path(str(ROOT/"experiments/2026-12-10-iter185/profiled_policy.py"))
WITNESSES=json.loads((ROOT/"experiments/2026-12-11-iter206/output-conditioned.txt").read_text())
START219=json.loads((ROOT/"experiments/2026-12-11-iter219/results.json").read_text())
AUDIT=runpy.run_path(str(ROOT/"experiments/2026-12-11-iter204/independent_audit.py"))
RETAINED={tuple(row["operator"]) for row in WITNESSES}
MAJORANA_OPERATOR=(3.0,4.5,1/6)
TARGET=np.array([105.0,3.0,0.447])
TOL=np.array([0.1,0.001,0.0001])
ALIGN="120"
POP,GENS,F,CR=80,240,0.70,0.85
SEEDS=(22501,22502,22503)


def anchors_206():
    anchors=[]
    for component in WITNESSES:
        for half in (0,1):
            valid=[r for r in component["runs"] if r["half"]==half and r["valid"]]
            if not valid:
                continue
            row=min(valid,key=lambda r:r["gate"])
            x=np.asarray(row["conditioned_inputs"],dtype=float)
            anchors.append((x-Q["LOW"])/(Q["HIGH"]-Q["LOW"]))
    assert len(anchors)==6
    return np.asarray(anchors)


def evaluate(points,group):
    left=INV["up_rotation"](group["signs"])
    rank,gate,model,lepton,valid=Q["evaluate"](
        points,left,group,group["root"],0,np.zeros(len(points)),compute_holdout=True)
    scored=INV["SHARED"]["evaluate"](model,1,left,group["operator"])
    atmospheric=scored[:,11]
    residuals=np.column_stack(((lepton[:,0]-TARGET[0])/TOL[0],
                               (lepton[:,1]-TARGET[1])/TOL[1],
                               (atmospheric-TARGET[2])/TOL[2]))
    loss=np.max(abs(residuals),axis=1)
    feasible=valid&(gate<=1)
    objective=np.where(feasible,loss,1e6+np.minimum(gate,1e5))
    return objective,gate,model,lepton,atmospheric,residuals,valid


def summarize_candidate(unit,group,seed,objective=None):
    values=evaluate(np.asarray(unit,dtype=float)[None,:],group)
    obj,gate,model,lepton,atmosphere,residuals,valid=values
    passes=bool(valid[0] and gate[0]<=1 and np.all(abs(residuals[0])<=1))
    return {"seed":seed,"unit_coordinates":np.asarray(unit,dtype=float).tolist(),
            "physical_inputs":model[0].tolist(),"valid":bool(valid[0]),"gate":float(gate[0]),
            "delta_deg":float(lepton[0,0]),"mee_meV":float(lepton[0,1]),
            "sin2_theta23":float(atmosphere[0]),
            "scaled_residuals":residuals[0].tolist(),
            "max_scaled_residual":float(obj[0] if objective is None else objective),
            "passes":passes}


def fit(group,anchor,seed):
    rng=np.random.default_rng(seed)
    population=rng.random((POP,7))
    population[0]=anchor
    population[1:12]=np.clip(anchor+rng.normal(0,0.06,(11,7)),0,1)
    objective=evaluate(population,group)[0]
    for _ in range(GENS):
        order=rng.permutation(POP)
        position=order.argsort()[:,None]
        offsets=rng.choice(np.arange(1,POP),3,replace=False)
        a,b,c=population[order[(position+offsets)%POP]].transpose(1,0,2)
        donor=np.clip(a+F*(b-c),0,1)
        cross=rng.random(population.shape)<CR
        cross[np.arange(POP),rng.integers(7,size=POP)]=True
        trial=np.where(cross,donor,population)
        next_objective=evaluate(trial,group)[0]
        better=next_objective<=objective
        population[better],objective[better]=trial[better],next_objective[better]
    ix=int(objective.argmin())
    return summarize_candidate(population[ix],group,seed,float(objective[ix]))


def replay_219_control():
    candidate=next(r for r in START219["alignments"] if r["alignment"]==ALIGN)
    group={k:candidate[k] for k in ("operator","alignment","signs","mirror","root")}
    record=summarize_candidate(candidate["best"]["unit_coordinates"],group,"iter219-control")
    assert record["passes"]
    independent=AUDIT["observe"](np.asarray([record["physical_inputs"]]),
        INV["up_rotation"](group["signs"]),1,group["operator"])
    indep_gate=AUDIT["forward_gate_and_determinant"](
        record["physical_inputs"],INV["up_rotation"](group["signs"]),1,
        group["operator"],group["signs"])
    np.testing.assert_allclose(indep_gate["independent_gate"],record["gate"],atol=1e-8,rtol=0)
    np.testing.assert_allclose(independent["delta_from_j_and_moduli_deg"],record["delta_deg"],atol=1e-7,rtol=0)
    np.testing.assert_allclose(independent["mee_meV"],record["mee_meV"],atol=1e-7,rtol=0)
    return {"record":record,"independent_delta_deg":independent["delta_from_j_and_moduli_deg"],
            "independent_mee_meV":independent["mee_meV"],
            "independent_gate":indep_gate["independent_gate"]}


def main():
    rng=np.random.default_rng(22501)
    uniform=rng.random((1024,7))
    anchors=anchors_206()
    local=np.clip(anchors[np.arange(1024)%len(anchors)]+
                  rng.normal(0,0.10,(1024,7)),0,1)
    points=np.vstack((uniform,local))
    classes=[tuple(map(float,op)) for op in OPS["representatives"]() if op[0]!=op[1]]
    assert len(classes)==27
    grid=[]
    for operator in classes:
        for signs in product((1,-1),repeat=2):
            group={"operator":list(operator),"alignment":ALIGN,"signs":list(signs),
                   "mirror":1,"root":1}
            result=evaluate(points,group)
            objective,gate,model,lepton,atmosphere,residuals,valid=result
            ix=int(objective.argmin())
            record=summarize_candidate(points[ix],group,"scan",float(objective[ix]))
            grid.append(group|{"valid_scan_points":int(valid.sum()),
                               "gate_pass_scan_points":int((valid&(gate<=1)).sum()),
                               "target_pass_scan_points":int((valid&(gate<=1)&(objective<=1)).sum()),
                               "best":record})

    # One independent fixed-target positive control; not used as a start.
    control=replay_219_control()
    # The 4 best distinct non-retained classes get 3 DE runs each. The class
    # under agent majorana's iter224 work remains scan/control only.
    grouped=[]
    for operator in classes:
        if operator in RETAINED or operator==MAJORANA_OPERATOR:
            continue
        candidates=[r for r in grid if tuple(r["operator"])==operator]
        grouped.append(min(candidates,key=lambda r:r["best"]["max_scaled_residual"]))
    selected=sorted(grouped,key=lambda r:r["best"]["max_scaled_residual"])[:4]
    refined=[]
    for row in selected:
        group={k:row[k] for k in ("operator","alignment","signs","mirror","root")}
        trials=[fit(group,row["best"]["unit_coordinates"],seed) for seed in SEEDS]
        refined.append(group|{"scan_start":row["best"],"fits":trials,
                              "best_fit":min(trials,key=lambda r:r["max_scaled_residual"])})

    out={"iteration":225,"alignment":ALIGN,
         "targets":{"delta_deg":105.0,"mee_meV":3.0,"sin2_theta23":0.447},
         "tolerances":{"delta_deg":0.1,"mee_meV":0.001,"sin2_theta23":0.0001,
                       "original_joint_gate":1.0},
         "protocol":{"scan_seed":22501,"global_points":1024,"local_points":1024,
                     "local_jitter_width":0.10,"scan_strata":len(grid),
                     "root_rule":"positive mirror, root index 1 per iter210–220",
                     "refined_operators":len(refined),"fit_seeds":SEEDS,
                     "population":POP,"generations":GENS,"F":F,"CR":CR},
         "iter219_control":control,"grid":grid,"refined":refined,
         "summary":{"scan_target_passes":sum(r["target_pass_scan_points"] for r in grid),
                    "scan_gate_passes":sum(r["gate_pass_scan_points"] for r in grid),
                    "scan_any_valid":sum(r["valid_scan_points"] for r in grid),
                    "refined_fit_passes":sum(f["passes"] for r in refined for f in r["fits"]),
                    "best_scan_nonmajorana":selected[0]["best"],
                    "best_fit_nonmajorana":min((r["best_fit"] for r in refined),
                        key=lambda r:r["max_scaled_residual"]) if refined else None}}
    path=HERE/"output-catalogue-120.json"
    path.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(path)


if __name__=="__main__":
    main()
