"""Reproduce the catalogue-wide profiled policy comparison."""

import json
import runpy
from fractions import Fraction
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
PHASE = runpy.run_path(str(ROOT / "2026-12-10-iter184" / "phase_elimination.py"))
CATALOGUE = runpy.run_path(str(ROOT / "2026-12-10-iter180" / "catalogue.py"))
POLICY = PHASE["POLICY"]


def representatives():
    groups = {}
    for row in CATALOGUE["PRIOR"]["TRIPLES"] + CATALOGUE["REST"]:
        x,y,z = (Fraction(value).limit_denominator(6) for value in row)
        groups.setdefault((y/x,z/x), row)
    return list(groups.values())


def maximize(offset, waves):
    a,b = np.triu_indices(6,k=1)
    wav = waves[:,a]-waves[:,b]
    off = offset[:,a]-offset[:,b]
    target = np.divide(-off,2*abs(wav),out=np.zeros_like(off),where=abs(wav)>0)
    roots = np.arccos(np.clip(target,-1,1))
    origin = np.angle(wav)
    stationary = -np.angle(waves)
    phases = np.column_stack((stationary,stationary+np.pi,roots-origin,-roots-origin))
    slack = (offset[:,None,:]+2*np.real(waves[:,None,:]*np.exp(1j*phases[:,:,None]))).min(axis=2)
    best = slack.argmax(axis=1)
    return slack[np.arange(len(offset)),best], phases[np.arange(len(offset)),best] % (2*np.pi)


def build():
    outputs, profiles = [], []
    widths = PHASE["FIT"]["PRIOR"]["WIDTH"][:3] * 2
    scales = widths[[2,2,1,1,0,0]]
    for operator in representatives():
        nodes, quark_count = POLICY["quark_nodes"](operator)
        if not len(nodes):
            continue
        mapping = np.linspace(0,len(nodes)-1,16).round().astype(int)
        bases = np.zeros((len(nodes),3,96,6))
        bases[...,0] = nodes[:,0,None,None]
        bases[...,1] = nodes[:,1,None,None]
        bases[...,5] = nodes[:,2,None,None]
        bases[...,2] = np.array([0.5,0,1])[None,:,None]
        bases[...,3] = np.arange(96)[None,None,:]/96
        flat = bases.reshape(-1,6)
        counts, rows, witnesses = [], [], []
        for alignment in (0,1):
            offset,waves,valid = PHASE["inequalities"](flat,alignment,operator)
            slack, phase = maximize(offset/scales,waves/scales)
            slack[~valid] = -100
            eligible = slack >= -1e-12
            if operator == (6,2,1.5):
                np.testing.assert_array_equal(eligible,PHASE["solve"](offset,waves,valid)[0])
            counts.append(int(eligible.sum()))
            if eligible.any():
                best = slack.argmax()
                point = flat[[best]].copy()
                point[:,4] = phase[best]/(2*np.pi)
                gate = float(PHASE["FIT"]["evaluate"](point,alignment,0.02,operator)[0,0])
                assert gate <= 1+1e-8
                witnesses.append({"alignment": alignment, "unit_point": point[0].tolist(), "gate": gate})
            rows.append(slack.reshape(len(nodes),3,96)[mapping])
        profiles.append(rows)
        outputs.append({"operator": operator, "accepted_quark_count": quark_count,
                        "physical_nodes": len(nodes), "feasible_bases": counts, "witnesses": witnesses})
    return outputs, np.asarray(profiles).swapaxes(0,1)


def run(table, seed, learn):
    rng = np.random.default_rng(seed)
    logits = [np.zeros((1,n)) for n in table.shape]
    groups = np.zeros(32,dtype=int)
    best = -np.inf
    discovered = set()
    for _ in range(48):
        states = [POLICY["sample"](row,groups,rng) for row in logits]
        actions = tuple(state[0] for state in states)
        value = table[actions]
        best = max(best,float(value.max()))
        discovered.update(actions[0][value >= -1e-12].tolist())
        if learn:
            reward = -np.log1p(np.maximum(0,-value))
            advantage = reward-reward.mean()
            for row,(idx,p,q) in zip(logits,states):
                w = advantage*0.9*p[0,idx]/q[0,idx]
                score = np.bincount(idx,weights=w,minlength=row.shape[1])-p[0]*w.sum()
                row[0] += 0.60*score/32
    return {"best_slack": best, "operators": sorted(discovered)}


if __name__ == "__main__":
    classes, tables = build()
    results = {}
    for label, learn in (("uniform",False),("rl",True)):
        grouped = []
        for table in tables:
            runs = [run(table,seed,learn) for seed in range(18301,18313)]
            grouped.append({"hits": sum(bool(r["operators"]) for r in runs),
                            "median_slack": float(np.median([r["best_slack"] for r in runs])),
                            "runs": runs})
        results[label] = grouped
    print(json.dumps({"classes": classes,"shape": tables.shape,"policies": results},indent=2))
