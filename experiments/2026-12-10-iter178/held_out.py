"""Reproduce the phase and effective-mass profile of all eligible CSD2 points."""

import json
import math
import runpy
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter177" / "conditioned_policy.py"))
PHASE, ANGLES = PRIOR["PHASE"], PRIOR["ANGLES"]
M3 = math.sqrt(2.514e-3)


def profile(ratio, alignment, indices):
    a = np.array([0, 1, -1])
    b = np.array(((1, 0, 2), (1, 2, 0))[alignment])
    phase_index, angle_index, correction_index = indices.T
    alpha, gamma = PHASE[phase_index], PHASE[correction_index]
    h = 6*(1+ratio)/math.sqrt(ratio) - 8*np.cos(alpha)
    coefficient = 8/(h+np.sqrt(h**2-400))*np.exp(1j*alpha)
    m = np.outer(a, a) + coefficient[:, None, None]*np.outer(b, b)
    _, mass, vh = np.linalg.svd(m)
    u = vh.conj().swapaxes(-1,-2)[..., ::-1]
    c, s = np.cos(ANGLES[angle_index]), np.sin(ANGLES[angle_index])*np.exp(1j*gamma)
    e, mu = c[:,None]*u[:,0] + s[:,None]*u[:,1], -s.conj()[:,None]*u[:,0] + c[:,None]*u[:,1]
    r = abs(e[:,2])**2
    x, y = abs(e[:,1])**2/(1-r), abs(mu[:,2])**2/(1-r)
    k = np.sqrt(x*(1-x)*y*(1-y)*r)
    cos = (x*y+(1-x)*(1-y)*r-1/6)/(2*k)
    quartet = e[:,0]*mu[:,1]*e[:,1].conj()*mu[:,0].conj()
    sin = quartet.imag/(k*(1-r))
    np.testing.assert_allclose(sin**2+cos**2, 1, atol=1e-10, rtol=0)
    delta = np.degrees(np.arctan2(sin, cos)) % 360
    row = np.column_stack((c.conj(), s.conj(), np.zeros_like(c)))
    mee = abs(np.einsum("ni,nij,nj->n", row, m, row)) * (M3/mass[:,0])
    q, t = abs(e[:,1])**2*M3*math.sqrt(ratio), abs(e[:,2])**2*M3
    lower, upper = abs(q-t), q+t
    assert np.all((mee >= lower-1e-10) & (mee <= upper+1e-10))
    return np.column_stack((delta, 1000*mee, 1000*lower, 1000*upper))


def envelope(values):
    branches = [values[values[:,0] < 180], values[values[:,0] >= 180]]
    return [{
        "count": len(points),
        "delta": [float(points[:,0].min()), float(points[:,0].max())],
        "mee_meV": [float(points[:,1].min()), float(points[:,1].max())],
        "free_phase_meV": [float(points[:,2].min()), float(points[:,3].max())],
    } for points in branches]


if __name__ == "__main__":
    by_alignment = [[], []]
    section_counts = []
    for ratio in (0.0299, 0.0290, 0.0308):
        _, _, eligible = PRIOR["section"](ratio)
        section_counts.append(eligible.sum(axis=(1,2,3)).tolist())
        for i in range(2):
            ids = np.argwhere(eligible[i])
            reflected = ids.copy()
            reflected[:, (0,2)] = -reflected[:, (0,2)] % len(PHASE)
            assert np.all(eligible[i][tuple(reflected.T)])
            original, mirror = profile(ratio, i, ids), profile(ratio, i, reflected)
            np.testing.assert_allclose(original[:,0]+mirror[:,0], 360, atol=1e-8, rtol=0)
            np.testing.assert_allclose(original[:,1], mirror[:,1], atol=1e-8, rtol=0)
            by_alignment[i].append(original)
    profiles = [envelope(np.concatenate(rows)) for rows in by_alignment]
    areas = []
    for a, b in zip(*profiles):
        x0, x1 = max(a["delta"][0], b["delta"][0]), min(a["delta"][1], b["delta"][1])
        y0, y1 = max(a["mee_meV"][0], b["mee_meV"][0]), min(a["mee_meV"][1], b["mee_meV"][1])
        area = sum((p["delta"][1]-p["delta"][0])*(p["mee_meV"][1]-p["mee_meV"][0])
                   for p in (a, b))
        areas.append(area-max(0,x1-x0)*max(0,y1-y0))
    print(json.dumps({"section_counts": section_counts, "profiles": profiles,
                      "rectangle_coverage_bits": -math.log2(sum(areas)/(360*20))}, indent=2))
