"""Eliminate the CSD2 charged-lepton phase using trigonometric inequalities."""

import json
import runpy
from pathlib import Path

import numpy as np


POLICY = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter183" / "hierarchical_policy.py"))
FIT = POLICY["FIT"]
TAU = 2*np.pi


def inequalities(bases, alignment, operator=(6, 2, 1.5)):
    down, tangent, ratio, alpha, _ = (FIT["LOW"]+(FIT["HIGH"]-FIT["LOW"])*bases[:,:5]).T
    r = np.tan(down)**2
    z, y, x = FIT["QUARK"]["entries"](r, tangent/np.hypot(1, tangent))
    cx, cy, cz = operator
    eta = 0.02*(2*bases[:,5]-1)
    e12, e21, e22 = cy*y*np.exp(eta), cz*z*np.exp(-eta), cx*x
    theta = 0.5*np.arctan2(2*e12*e22, e21**2+e22**2-e12**2)
    c, s = np.cos(theta)[:,None], np.sin(theta)[:,None]
    a = np.array([0,1,-1])
    b = np.array(((1,0,2),(1,2,0))[alignment])
    h = 6*(1+ratio)/np.sqrt(ratio)-8*np.cos(alpha)
    eps = 8/(h+np.sqrt(h**2-400))
    matrix = np.outer(a,a)+(eps*np.exp(1j*alpha))[:,None,None]*np.outer(b,b)
    _, _, vh = np.linalg.svd(matrix)
    vectors = vh.conj().swapaxes(-1,-2)[..., ::-1]
    e, mu = vectors[:,0], vectors[:,1]
    constant = c*c*abs(e)**2+s*s*abs(mu)**2
    coefficient = c*s*mu*e.conj()
    centre, width = FIT["PRIOR"]["TARGET"][:3], FIT["PRIOR"]["WIDTH"][:3]
    lower, upper = centre-2*width, centre+2*width
    total = abs(e[:,2])**2+abs(mu[:,2])**2
    p2, p3 = constant[:,1], constant[:,2]
    b2, b3 = coefficient[:,1], coefficient[:,2]
    offset = np.column_stack((p3-lower[2], upper[2]-p3,
                              total-lower[1]-(1-lower[1])*p3,
                              upper[1]-total+(1-upper[1])*p3,
                              p2-lower[0]*(1-p3), upper[0]*(1-p3)-p2))
    waves = np.column_stack((b3,-b3,-(1-lower[1])*b3,(1-upper[1])*b3,
                             b2+lower[0]*b3,-b2-upper[0]*b3))
    q = FIT["QUARK"]["double_ratio"](e12**2+e21**2+e22**2, cy*cz, r)
    valid = (q >= 10.25) & (q <= 10.91) & (eps >= 0.06) & (eps <= 0.20)
    return offset, waves, valid


def accepted(offset, waves, valid, phases, tolerance=0):
    margin = offset[:,None,:]+2*np.real(waves[:,None,:]*np.exp(1j*phases[:,:,None]))
    return valid[:,None] & (margin.min(axis=2) >= -tolerance)


def solve(offset, waves, valid):
    magnitude = 2*abs(waves)
    target = np.divide(-offset, magnitude, out=np.zeros_like(offset), where=magnitude>0)
    angle = np.arccos(np.clip(target,-1,1))
    origin = np.angle(waves)
    roots = np.sort(np.column_stack(((angle-origin)%TAU,(-angle-origin)%TAU,
                                      np.zeros(len(offset)),np.full(len(offset),TAU))),axis=1)
    phases = np.column_stack((roots, (roots[:,1:]+roots[:,:-1])/2))
    hits = accepted(offset,waves,valid,phases,1e-14)
    return hits.any(axis=1), phases[np.arange(len(offset)),hits.argmax(axis=1)] % TAU


def sample(mask, seed):
    rng = np.random.default_rng(seed)
    hits = np.flatnonzero(mask[rng.integers(len(mask),size=1536)])
    return int(hits[0]+1) if hits.size else None


if __name__ == "__main__":
    nodes, _ = POLICY["quark_nodes"]()
    oracle = POLICY["table"](nodes) <= 1
    output = []
    for alignment in (0,1):
        bases = np.empty((16,3,96,6))
        bases[:,:,:,0] = nodes[:,0,None,None]
        bases[:,:,:,1] = nodes[:,1,None,None]
        bases[:,:,:,5] = nodes[:,2,None,None]
        bases[:,:,:,2] = np.array([0.5,0,1])[None,:,None]
        bases[:,:,:,3] = np.arange(96)[None,None,:]/96
        bases[:,:,:,4] = 0
        bases = bases.reshape(-1,6)
        offset,waves,valid = inequalities(bases,alignment)
        discrete = accepted(offset,waves,valid,TAU*np.arange(96)[None,:]/96)
        np.testing.assert_array_equal(discrete,oracle[alignment].reshape(-1,96))
        solved, phase = solve(offset,waves,valid)
        points = bases[solved].copy()
        points[:,4] = phase[solved]/TAU
        gate = FIT["evaluate"](points,alignment,match_width=0.02)[:,0]
        assert np.all(gate <= 1+1e-8)
        output.append({
            "alignment": ("102","120")[alignment], "base_count": len(bases),
            "discrete_feasible_bases": int(discrete.any(axis=1).sum()),
            "continuous_feasible_bases": int(solved.sum()),
            "continuous_only_bases": int((solved & ~discrete.any(axis=1)).sum()),
            "max_witness_gate": float(gate.max()),
            "discrete_first_queries": [sample(discrete.ravel(), seed) for seed in range(18301,18313)],
            "analytic_first_queries": [sample(solved, seed) for seed in range(18301,18313)],
        })
    print(json.dumps(output,indent=2))
