"""Profile Majorana-mass witnesses for both feasible CP half-circles."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
PAST = json.loads((ROOT / "2026-12-11-iter206" / "output-conditioned.txt").read_text())
SIZE = CHECK["SIZE"]


def optimize(component, left, half, cap, direction, seed):
    baseline = min((row for row in component["runs"] if row["half"] == half),
                   key=lambda row: row["rank"])
    assert baseline["rank"] <= 1
    root = baseline["root"]
    anchor = (np.array(baseline["conditioned_inputs"])-CHECK["LOW"])/(CHECK["HIGH"]-CHECK["LOW"])
    if cap:
        anchor = np.r_[anchor,0.5]
    rng = np.random.default_rng(seed)
    current = rng.random((SIZE,len(anchor)))
    current[0] = anchor
    current[1:12] = np.clip(anchor+rng.normal(0,0.06,(11,len(anchor))),0,1)

    def evaluate(points):
        eta = np.radians(cap)*(2*points[:,7]-1) if cap else None
        rank,gate,model,lepton,valid = CHECK["evaluate"](points[:,:7],left,component,root,half,eta)
        # Leave a numerical margin for the independent single-point gate check.
        objective = np.where(rank<=1-1e-10,direction*lepton[:,1],1000+rank)
        return objective,gate,model,lepton,valid

    score = evaluate(current)[0]
    assert score[0] < 1000
    for _ in range(240):
        order = rng.permutation(SIZE)
        positions = order.argsort()[:,None]
        a,b,c = current[order[(positions+rng.choice(np.arange(1,SIZE),3,replace=False))%SIZE]].transpose(1,0,2)
        donor = np.clip(a+0.70*(b-c),0,1)
        cross = rng.random(current.shape)<0.85
        cross[np.arange(SIZE),rng.integers(len(anchor),size=SIZE)] = True
        trial = np.where(cross,donor,current)
        new = evaluate(trial)[0]
        better = new <= score
        current[better],score[better] = trial[better],new[better]
    index = score.argmin()
    point = current[[index]]
    _,gate,model,lepton,valid = evaluate(point)
    assert valid[0] and gate[0]<=1 and bool(lepton[0,0]>=180)==bool(half)
    return {"seed":seed,"root":root,"unit_coordinates":point[0].tolist(),
            "gate":float(gate[0]),"delta":float(lepton[0,0]),"mee_meV":float(lepton[0,1]),
            "eta_degrees":float(cap*(2*point[0,7]-1)) if cap else 0,
            "physical_inputs":model[0].tolist()}


def main():
    rows = []
    for component in PAST:
        left = CHECK["INVERSE"]["up_rotation"](component["signs"])
        cases = []
        for half,cap in product((0,1),(0,2)):
            extrema = []
            for direction in (1,-1):
                trials = [optimize(component,left,half,cap,direction,seed) for seed in (20701,20702)]
                extrema.append(min(trials,key=lambda row:direction*row["mee_meV"]))
            cases.append({"half":half,"cap_degrees":cap,"min":extrema[0],"max":extrema[1]})
        rows.append({key:component[key] for key in ("operator","alignment","signs","mirror")} | {"cases":cases})
    print(json.dumps(rows,indent=2))


if __name__ == "__main__":
    main()
