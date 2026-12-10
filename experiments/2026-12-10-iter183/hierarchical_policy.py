"""Compare policies on the quark-conditioned CSD2 actions."""

import json
import runpy
from pathlib import Path

import numpy as np


FIT = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter181" / "joint_fit.py"))
SIZES = (2, 16, 3, 96, 96)


def quark_nodes(operator=(6, 2, 1.5)):
    axis = np.linspace(0, 1, 21)
    points = np.stack(np.meshgrid(axis, axis, axis, indexing="ij"), axis=-1).reshape(-1, 3)
    down, tangent, eta = (np.array([0.2169, 0.2016, -0.02])
                          + points*np.array([0.0072, 0.0132, 0.04])).T
    r = np.tan(down)**2
    z, y, x = FIT["QUARK"]["entries"](r, tangent/np.hypot(1, tangent))
    cx, cy, cz = operator
    a, b, d = cy*y*np.exp(eta), cz*z*np.exp(-eta), cx*x
    q = FIT["QUARK"]["double_ratio"](a*a+b*b+d*d, cy*cz, r)
    angle = 0.5*np.arctan2(2*a*d, b*b+d*d-a*a)
    accepted = np.flatnonzero((q >= 10.25) & (q <= 10.91))
    ordered = accepted[np.argsort(angle[accepted], kind="stable")]
    if not len(ordered):
        return points[:0], 0
    indices = ordered[np.linspace(0, len(ordered)-1, min(16,len(ordered))).round().astype(int)]
    return points[indices], len(ordered)


def table(nodes):
    gate = np.empty(SIZES)
    phase = np.arange(96)/96
    alpha, gamma = np.meshgrid(phase, phase, indexing="ij")
    points = np.empty((alpha.size, 6))
    points[:,3], points[:,4] = alpha.ravel(), gamma.ravel()
    for alignment in range(2):
        for i, (down, tan_d, eta) in enumerate(nodes):
            points[:,(0,1,5)] = [down, tan_d, eta]
            for j, ratio in enumerate((0.5, 0.0, 1.0)):
                points[:,2] = ratio
                scores = FIT["evaluate"](points, alignment, match_width=0.02)
                gate[alignment,i,j] = scores[:,0].reshape(96,96)
    return gate


def sample(logits, groups, rng):
    p = np.exp(logits-logits.max(axis=1, keepdims=True))
    p /= p.sum(axis=1, keepdims=True)
    q = 0.9*p + 0.1/p.shape[1]
    samples = (q[groups].cumsum(axis=1) < rng.random((len(groups),1))).sum(axis=1)
    return samples, p, q


def run(gate, seed, mode):
    rng = np.random.default_rng(seed)
    batch_size = 32
    logits = [np.zeros((12 if mode == "conditional" and i == 4 else 1, n))
              for i, n in enumerate(SIZES)]
    best = np.inf
    seen = np.zeros(2,dtype=bool)
    for _ in range(96):
        actions, states = [], []
        for i, row in enumerate(logits):
            groups = actions[3]//8 if i == 4 and len(row) == 12 else np.zeros(batch_size,dtype=int)
            sampled, p, q = sample(row, groups, rng)
            actions.append(sampled)
            states.append((row, groups, sampled, p, q))
        value = gate[tuple(actions)]
        best = min(best, float(value.min()))
        seen[actions[0][value <= 1]] = True
        if mode == "uniform":
            continue
        reward = -np.log1p(value**2)
        advantage = reward-reward.mean()
        for row, groups, sampled, p, q in states:
            w = advantage*0.9*p[groups,sampled]/q[groups,sampled]
            gradient = -p*np.bincount(groups,weights=w,minlength=len(row))[:,None]
            np.add.at(gradient, (groups,sampled), w)
            row += 0.60*gradient/batch_size
    return {"seed": seed, "best_gate": best, "seen": seen.tolist()}


if __name__ == "__main__":
    nodes, quark_count = quark_nodes()
    gate = table(nodes)
    output = {"eligible_quark_nodes": quark_count, "sampled_quark_nodes": nodes.tolist(),
              "grid_size": gate.size, "eligible_counts": (gate<=1).sum(axis=(1,2,3,4)).tolist(),
              "min_gates": gate.min(axis=(1,2,3,4)).tolist(), "policies": {}}
    for mode in ("uniform", "factorized", "conditional"):
        runs = [run(gate, seed, mode) for seed in range(18301,18313)]
        seen = np.array([r["seen"] for r in runs])
        output["policies"][mode] = {
            "runs": runs, "per_alignment_hits": seen.sum(axis=0).tolist(),
            "both": int(seen.all(axis=1).sum()),
            "median_best_gate": float(np.median([r["best_gate"] for r in runs])),
        }
    print(json.dumps(output, indent=2))
