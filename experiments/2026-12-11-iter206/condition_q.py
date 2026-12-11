"""Reproduce the double-mass-ratio inverse and zero-mismatch search."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
LEPTON = runpy.run_path(str(ROOT / "2026-12-11-iter200" / "lepton_holdout.py"))
INVERSE = LEPTON["INVERSE"]
LOW = INVERSE["LOW"].copy()
HIGH = INVERSE["HIGH"].copy()
LOW[4], HIGH[4] = 10.25, 10.91
SIZE = 80


def roots(physical, left, mirror, operator):
    k, ratio, r_down, _, q, _, _ = physical.T
    ckm = left.conj().T
    a, b = ckm[:, 0].imag, ckm[:, 1].real
    system = np.array([[a[0]**2-b[0]**2, -2*a[0]*b[0]],
                       [b[2]**2-a[2]**2, 2*a[2]*b[2]]])
    td2 = (a[2]**2+b[2]**2)*ratio**2/(1+ratio**2)
    sine2, cross = np.linalg.solve(system, np.stack((k*k-b[0]**2, td2-a[2]**2)))
    valid = (sine2 > 0) & (sine2 < 1) & (cross**2 <= sine2*(1-sine2))
    sine2 = np.clip(sine2, 1e-12, 1-1e-12)
    sine, cosine = np.sqrt(sine2), np.sqrt(1-sine2)
    phase_sine = np.clip(cross / (sine*cosine), -1, 1)
    phase = mirror*np.sqrt(1-phase_sine**2) + 1j*phase_sine
    h11 = cosine**2*r_down**2+sine2
    h22 = sine2*r_down**2+cosine**2
    h12 = sine*cosine*phase.real*(1-r_down**2)
    cx, cy, cz = operator
    linear = 2*cy*h12
    constant = cz**2*h11+cy**2*h22-cy*cz*(q+r_down**2/q)
    disc = linear**2-4*h11*constant
    offset = np.sqrt(np.maximum(0,disc))
    t = np.stack(((-linear-offset)/(2*h11),(-linear+offset)/(2*h11)), axis=1)
    z = np.divide(cx-cy,t,out=np.full_like(t,np.inf),where=t!=0)
    return z, valid & (disc >= 0)


def evaluate(points, left, component, branch, half, phase_mismatch=None, compute_holdout=True):
    alignment = int(component["alignment"] == "120")
    mirror, operator = component["mirror"], component["operator"]
    physical = LOW + (HIGH-LOW)*points
    z, real = roots(physical,left,mirror,operator)
    z = z[:,branch]
    allowed = real & (z>=0.13) & (z<=0.42)
    inputs = physical.copy()
    inputs[:,4] = np.clip(z,0.13,0.42)
    unit = (inputs-INVERSE["LOW"])/(INVERSE["HIGH"]-INVERSE["LOW"])
    gate,model,values = INVERSE["evaluate"](unit,left,alignment,mirror,operator,phase_mismatch)
    # The forward score tests the heavy-mixing cap and the other original gates.
    np.testing.assert_allclose(values[allowed,9],physical[allowed,4],atol=1e-10,rtol=0)
    lepton = LEPTON["held_out"](model,left,alignment,operator,phase_mismatch) if compute_holdout else None
    branch_penalty = 0 if lepton is None else 100*((lepton[:,0]>=180) != bool(half))
    rank = np.where(allowed & (gate<1000),gate+branch_penalty,
                    2000+np.minimum(100,np.maximum(0.13-z,z-0.42))+0.01*(~real))
    return rank,gate,model,lepton,allowed


def fit(component,left,branch,half,seed,anchor):
    rng = np.random.default_rng(seed)
    population = rng.random((SIZE,7))
    population[0] = anchor
    population[1:12] = np.clip(anchor+rng.normal(0,0.06,(11,7)),0,1)
    rank = evaluate(population,left,component,branch,half)[0]
    for _ in range(240):
        order = rng.permutation(SIZE)
        positions = order.argsort()[:,None]
        a,b,c = population[order[(positions+rng.choice(np.arange(1,SIZE),3,replace=False))%SIZE]].transpose(1,0,2)
        trial = np.clip(a+0.70*(b-c),0,1)
        cross = rng.random(population.shape)<0.85
        cross[np.arange(SIZE),rng.integers(7,size=SIZE)] = True
        trial = np.where(cross,trial,population)
        new = evaluate(trial,left,component,branch,half)[0]
        better = new <= rank
        population[better],rank[better] = trial[better],new[better]
    index = rank.argmin()
    point = population[[index]]
    ranked,score,model,lepton,valid = evaluate(point,left,component,branch,half)
    return {"seed":seed,"root":branch,"half":half,"rank":float(ranked[0]),"gate":float(score[0]),
            "conditioned_inputs":(LOW+(HIGH-LOW)*point[0]).tolist(),"physical_inputs":model[0].tolist(),
            "lepton":lepton[0].tolist(),"valid":bool(valid[0] and score[0]<1000)}


def profile(component):
    left = INVERSE["up_rotation"](component["signs"])
    alignment = int(component["alignment"]=="120")
    mirror,operator = component["mirror"],component["operator"]
    best = min(component["fits"],key=lambda row:row["score"])
    unit = (np.array(best["conditioned_inputs"])-INVERSE["LOW"])/(INVERSE["HIGH"]-INVERSE["LOW"])
    gate,_,values = INVERSE["evaluate"](unit[None,:],left,alignment,mirror,operator)
    inputs = np.array(best["conditioned_inputs"])
    z = inputs[4]
    inputs[4] = values[0,9]
    recovered,real = roots(inputs[None,:],left,mirror,operator)
    np.testing.assert_allclose(gate[0],best["score"],atol=1e-10,rtol=0)
    assert real[0] and np.min(abs(recovered[0]-z))<1e-10
    anchor = (inputs-LOW)/(HIGH-LOW)
    runs = [fit(component,left,branch,half,seed,anchor)
            for branch in (0,1) for half in (0,1) for seed in range(20601,20604)]
    return {key:component[key] for key in ("operator","alignment","signs","mirror")} | {
        "runs":runs,"control_recovered_z":z,
    }


if __name__ == "__main__":
    print(json.dumps([profile(c) for c in LEPTON["PAST"]["refinements"]],indent=2))
