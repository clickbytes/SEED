"""Reproduce the expanded exact-matching vectorlike catalogue search."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
OPS = runpy.run_path(str(ROOT / "2026-12-10-iter185" / "profiled_policy.py"))
WITNESSES = json.loads((ROOT / "2026-12-11-iter206" / "output-conditioned.txt").read_text())
RETAINED = {tuple(row["operator"]) for row in WITNESSES}


def evaluate(points, left, group):
    op = group["operator"]
    a = int(group["alignment"] == "120")
    if op[0] == op[1]:
        gate, model, _ = CHECK["INVERSE"]["evaluate"](points,left,a,group["mirror"],op)
        return gate,gate,model
    rank,gate,model,_,valid = CHECK["evaluate"](points,left,group,group["root"],0,compute_holdout=False)
    return np.where(valid,gate,rank),gate,model


def scan(mirrors=(-1, 1)):
    rng = np.random.default_rng(20901)
    anchors = []
    for row in WITNESSES:
        for half in (0,1):
            point = min((r for r in row["runs"] if r["half"]==half),key=lambda r:r["rank"])
            anchors.append(point["conditioned_inputs"])
    anchors = (np.array(anchors)-CHECK["LOW"])/(CHECK["HIGH"]-CHECK["LOW"])
    uniform = rng.random((1024,7))
    local = np.clip(anchors[np.arange(1024)%len(anchors)]+rng.normal(0,0.10,(1024,7)),0,1)
    points = np.vstack((uniform,local))
    results = []
    for signs in product((1,-1),repeat=2):
        left = CHECK["INVERSE"]["up_rotation"](signs)
        for operator in OPS["representatives"]():
            for mirror,alignment,root in product(mirrors,("102","120"),(0,1)):
                if operator[0]==operator[1] and root==1:
                    continue
                group = {"operator":operator,"alignment":alignment,"signs":signs,
                         "mirror":mirror,"root":root}
                rank,gate,model = evaluate(points,left,group)
                hit = rank<=1
                index = rank.argmin()
                mass_range = None
                if hit.any():
                    lepton = CHECK["LEPTON"]["held_out"](model[hit],left,int(alignment=="120"),operator)
                    mass_range = [float(lepton[:,1].min()),float(lepton[:,1].max())]
                results.append(group | {"best_rank":float(rank[index]),"best_gate":float(gate[index]),
                                        "eligible":int(hit.sum()),"mee_range":mass_range,
                                        "anchor":points[index].tolist()})
    return results


def fit(group,seed):
    rng = np.random.default_rng(seed)
    left = CHECK["INVERSE"]["up_rotation"](group["signs"])
    points = rng.random((80,7))
    points[0] = group["anchor"]
    points[1:12] = np.clip(points[0]+rng.normal(0,0.06,(11,7)),0,1)
    rank = evaluate(points,left,group)[0]
    for _ in range(240):
        order = rng.permutation(80)
        position = order.argsort()[:,None]
        a,b,c = points[order[(position+rng.choice(np.arange(1,80),3,replace=False))%80]].transpose(1,0,2)
        mutant = np.clip(a+0.70*(b-c),0,1)
        crossover = rng.random(points.shape)<0.85
        crossover[np.arange(80),rng.integers(7,size=80)] = True
        trial = np.where(crossover,mutant,points)
        next_rank = evaluate(trial,left,group)[0]
        better = next_rank<=rank
        points[better],rank[better] = trial[better],next_rank[better]
    point = points[[rank.argmin()]]
    rank,gate,model = evaluate(point,left,group)
    delta,mee = None,None
    if rank[0]<=1:
        lepton = CHECK["LEPTON"]["held_out"](model,left,int(group["alignment"]=="120"),group["operator"])
        delta,mee = float(lepton[0,0]),float(lepton[0,1])
    return {"seed":seed,"unit":point[0].tolist(),"rank":float(rank[0]),"gate":float(gate[0]),
            "delta":delta,"mee_meV":mee}


if __name__ == "__main__":
    grid = scan()
    refined = []
    for alignment in ("102","120"):
        seen = set(RETAINED)
        rows = sorted((r for r in grid if r["alignment"]==alignment),key=lambda r:r["best_rank"])
        for row in rows:
            operator = tuple(row["operator"])
            if operator in seen:
                continue
            seen.add(operator)
            refined.append(row | {"fits":[fit(row,seed) for seed in (20901,20902,20903)]})
            if len(seen)==len(RETAINED)+4:
                break
    print(json.dumps({"grid_groups":len(grid),"grid_points":len(grid)*2048,
                      "grid_hits":[row for row in grid if row["eligible"]],
                      "refined":refined},indent=2))
