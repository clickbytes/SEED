"""Reproduce the masked catalogue-wide vectorlike policy comparison."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
INVERSE = runpy.run_path(str(ROOT / "2026-12-11-iter198" / "inverse_factor.py"))
PAST = json.loads((ROOT / "2026-12-11-iter198" / "output-inverse.txt").read_text())
OPS = runpy.run_path(str(ROOT / "2026-12-10-iter185" / "profiled_policy.py"))
OPERATORS = OPS["representatives"]()
POLICY = OPS["POLICY"]
LOW,HIGH = INVERSE["LOW"],INVERSE["HIGH"]


def groups():
    rng = np.random.default_rng(19901)
    covered = []
    for signs in sorted({tuple(row["signs"]) for row in PAST}):
        left = INVERSE["up_rotation"](signs)
        for mirror in (-1,1):
            point = min((run for row in PAST if tuple(row["signs"])==signs and row["mirror"]==mirror
                         for run in row["runs"]),key=lambda run:run["score"])
            anchor = (np.array(point["conditioned_inputs"])-LOW)/(HIGH-LOW)
            candidates = np.vstack((rng.random((2048,7)),
                                    np.clip(anchor+rng.normal(0,0.12,(2048,7)),0,1)))
            physical = LOW+(HIGH-LOW)*candidates
            model,valid,_ = INVERSE["reconstruct"](physical,left,mirror)
            filtered = np.flatnonzero(valid)
            if not len(filtered):
                continue
            diagnostics = INVERSE["SHARED"]["evaluate"](model[filtered],0,left)[:,13:15]
            assert np.all(np.isfinite(diagnostics))
            keep = ((diagnostics[:,0]>=78.1)&(diagnostics[:,0]<=91.5)
                    &(diagnostics[:,1]>=60)&(diagnostics[:,1]<=76))
            filtered = filtered[keep]
            if len(filtered):
                selected = rng.choice(filtered,128,replace=len(filtered)<128)
                covered.append((signs,mirror,left,candidates[selected],len(filtered)))
    return covered


def oracle(covered):
    results = np.empty((len(covered),128,len(OPERATORS),2,48))
    for g,(_,mirror,left,bases,_) in enumerate(covered):
        points = np.broadcast_to(bases[:,None,:],(128,48,7)).copy()
        points[...,6] = np.arange(48)[None,:]/48
        flat = points.reshape(-1,7)
        for i,op in enumerate(OPERATORS):
            for a in range(2):
                scores,_,_ = INVERSE["evaluate"](flat,left,a,mirror,op)
                results[g,:,i,a] = scores.reshape(128,48)
    return results


def run(table,seed,learn):
    rng = np.random.default_rng(seed)
    logits = [np.zeros((1,n)) for n in table.shape]
    zero = np.zeros(64,dtype=int)
    best = float("inf")
    hits = 0
    for _ in range(96):
        sample = [POLICY["sample"](row,zero,rng) for row in logits]
        gate = table[tuple(item[0] for item in sample)]
        best = min(best,float(gate.min()))
        hits += int((gate<=1).sum())
        if learn:
            reward = -np.log1p(gate*gate)
            adv = reward-reward.mean()
            for row,(idx,p,q) in zip(logits,sample):
                weights = adv*0.9*p[0,idx]/q[0,idx]
                grad = np.bincount(idx,weights=weights,minlength=row.shape[1])-p[0]*weights.sum()
                row[0] += 0.60*grad/64
    return {"seed":seed,"best_gate":best,"hits":hits}


if __name__ == "__main__":
    covered = groups()
    table = oracle(covered)
    summaries = {}
    for name,learn in (("uniform",False),("rl",True)):
        runs = [run(table,seed,learn) for seed in range(19901,19913)]
        summaries[name] = {"runs":runs,"hit_runs":sum(r["hits"]>0 for r in runs),
                           "median_best_gate":float(np.median([r["best_gate"] for r in runs]))}
    trims = []
    ranks = table.min(axis=(1,4))
    for index in np.argsort(ranks.ravel())[:3]:
        g,i,a = np.unravel_index(index,ranks.shape)
        signs,mirror,left,bases,_ = covered[g]
        b,p = np.unravel_index(table[g,:,i,a,:].argmin(),(128,48))
        anchor = bases[b].copy()
        anchor[6] = p/48
        control,_,_ = INVERSE["evaluate"](anchor[None,:],left,a,mirror,OPERATORS[i])
        assert abs(control[0]-ranks[g,i,a]) < 1e-10
        fits = [INVERSE["fit"](left,a,mirror,seed,OPERATORS[i],anchor)
                for seed in range(19901,19905)]
        trims.append({"signs":signs,"mirror":mirror,"alignment":("102","120")[a],
                      "operator":OPERATORS[i],"grid_gate":float(ranks[g,i,a]),"fits":fits})
    print(json.dumps({"groups":[(s,m,n) for s,m,_,_,n in covered],"shape":table.shape,
                      "grid_hits":int((table<=1).sum()),"policies":summaries,
                      "refinements":trims},indent=2))
