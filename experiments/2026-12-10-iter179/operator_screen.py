"""Screen the first fifteen published Clebsch triples against the CSD2 grid."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
QUARK = runpy.run_path(str(ROOT / "2026-12-10-iter173" / "su5_screen.py"))
NEUTRINO = runpy.run_path(str(ROOT / "2026-12-10-iter177" / "conditioned_policy.py"))
TRIPLES = [
    (3, 1/6, 9/2), (9/2, 1/6, 9), (6, 1/2, 6),
    (3, 1/6, 6), (9/2, 1/2, 3), (6, 2/3, 9/2),
    (3, 1/2, 3/2), (9/2, 1/2, 9/2), (6, 2/3, 6),
    (3, 1/2, 2), (9/2, 2/3, 3), (6, 1, 3),
    (3, 2/3, 1), (9/2, 1, 3/2), (6, 3/2, 2),
]


def screen(triples, mesh):
    r_axis = np.linspace(np.tan(0.2169)**2, np.tan(0.2241)**2, mesh)
    tangents = np.linspace(0.2016, 0.2148, mesh)
    r, s = np.meshgrid(r_axis, tangents/np.hypot(1, tangents), indexing="ij")
    z, y, x = QUARK["entries"](r, s)
    populations = [
        NEUTRINO["section"](ratio)[2].sum(axis=(1, 3))
        for ratio in (0.0299, 0.0290, 0.0308)
    ]
    populations = sum(populations)
    results = []
    for cx, cy, cz in triples:
        e = np.stack((np.zeros_like(x), cy*y, cz*z, cx*x), axis=-1).reshape(*x.shape, 2, 2)
        left, singular, _ = np.linalg.svd(e)
        trace = (cy*y)**2 + (cz*z)**2 + (cx*x)**2
        p = cy*cz
        q = QUARK["double_ratio"](trace, p, r)
        np.testing.assert_allclose(q, r*singular[...,0]/singular[...,1], rtol=0, atol=1e-10)
        angles = np.arcsin(abs(left[...,0,0]))
        low, high = QUARK["OBSERVED"]
        accepted = (q >= low) & (q <= high)
        interval = None
        overlaps = [0, 0]
        if np.any(accepted):
            bounds = [angles[accepted].min(), angles[accepted].max()]
            grid = NEUTRINO["ANGLES"]
            overlaps = populations[:, (grid >= bounds[0]) & (grid <= bounds[1])].sum(axis=1).tolist()
            interval = np.degrees(bounds).tolist()
        distance = np.maximum(0, np.maximum(low-q, q-high))
        results.append({
            "clebsches": [cx, cy, cz], "q_range": [float(q.min()), float(q.max())],
            "q_pass": int(accepted.sum()), "distance_to_q_band": float(distance.min()),
            "charged_angle_envelope_deg": interval, "csd2_grid_overlap": overlaps,
        })
    return results


if __name__ == "__main__":
    print(json.dumps(screen(TRIPLES, 65), indent=2))
