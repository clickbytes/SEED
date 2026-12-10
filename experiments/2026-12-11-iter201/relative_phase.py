"""Reproduce the lepton-relative phase stress test for the shared factor."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
HOLDOUT = runpy.run_path(str(ROOT / "2026-12-11-iter200" / "lepton_holdout.py"))
INVERSE = HOLDOUT["INVERSE"]
LOW,HIGH = INVERSE["LOW"],INVERSE["HIGH"]
SIZE = 80


def eta_of(unit):
    return (unit*2-1)*np.pi


def evaluate(candidates,left,alignment,mirror,operator):
    eta = eta_of(candidates[:,7])
    gates,physical,_ = INVERSE["evaluate"](candidates[:,:7],left,alignment,mirror,operator,eta)
    extra = HOLDOUT["held_out"](physical,left,alignment,operator,eta)
    feasible = (gates<=1)&(extra[:,0]>=180)
    rank = np.where(feasible,abs(eta),1000+gates)
    return rank,np.column_stack((gates,extra,eta))


def optimize(left,alignment,mirror,operator,anchor,seed):
    rng = np.random.default_rng(seed)
    current = rng.random((SIZE,8))
    current[0] = anchor
    current[1:12] = np.clip(anchor+rng.normal(0,0.06,(11,8)),0,1)
    rank,data = evaluate(current,left,alignment,mirror,operator)
    for _ in range(240):
        order = rng.permutation(SIZE)
        position = order.argsort()[:,None]
        a,b,c = current[order[(position+rng.choice(np.arange(1,SIZE),3,replace=False))%SIZE]].transpose(1,0,2)
        mutant = np.clip(a+0.7*(b-c),0,1)
        cross = rng.random(current.shape)<0.85
        cross[np.arange(SIZE),rng.integers(8,size=SIZE)] = True
        trial = np.where(cross,mutant,current)
        trial_rank,trial_data = evaluate(trial,left,alignment,mirror,operator)
        better = trial_rank<=rank
        current[better],rank[better],data[better] = trial[better],trial_rank[better],trial_data[better]
    index = rank.argmin()
    return {"seed":seed,"unit_coordinates":current[index].tolist(),"gate":float(data[index,0]),
            "delta":float(data[index,1]),"mee_meV":float(data[index,2]),
            "eta_degrees":float(np.degrees(data[index,4]))}


def profile(component):
    left = INVERSE["up_rotation"](component["signs"])
    alignment = int(component["alignment"]=="120")
    mirror,op = component["mirror"],component["operator"]
    start = min(component["fits"],key=lambda row:row["score"])
    unit = (np.array(start["conditioned_inputs"])-LOW)/(HIGH-LOW)
    point = np.array([start["physical_inputs"]])
    baseline = HOLDOUT["held_out"](point,left,alignment,op)[0]
    _,_,charged,_ = INVERSE["SHARED"]["blocks"](point,op)
    h12 = (charged @ charged.conj().swapaxes(-1,-2))[0,0,1]
    eta = np.angle(np.exp(-2j*np.angle(h12)))
    unit[6] = 1-unit[6]
    anchor = np.r_[unit,(1+eta/np.pi)/2]
    _,reflected = evaluate(anchor[None,:],left,alignment,mirror,op)
    gate,delta,mass,*_ = reflected[0]
    np.testing.assert_allclose([gate,delta,mass],
                               [start["score"],360-baseline[0],baseline[1]],rtol=0,atol=1e-8)
    results = [optimize(left,alignment,mirror,op,anchor,seed) for seed in range(20101,20105)]
    return {"operator":op,"alignment":component["alignment"],"signs":component["signs"],
            "mirror":mirror,"exact_reflection_eta_degrees":float(np.degrees(eta)),
            "exact_reflected_delta":float(delta),"fits":results}


if __name__ == "__main__":
    print(json.dumps([profile(c) for c in HOLDOUT["PAST"]["refinements"]],indent=2))
