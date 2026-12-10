"""Verify the common massless-state invariant in the two CSD2 alignments."""

import json

import numpy as np


def control():
    rng = np.random.default_rng(17501)
    a = np.array([0, 1, -1])
    max_error = 0.0
    for alignment in ((1, 0, 2), (1, 2, 0)):
        b = np.array(alignment)
        kernel = np.cross(a, b)
        kernel = kernel / np.linalg.norm(kernel)
        for _ in range(4096):
            alpha, phase = rng.uniform(0, 2*np.pi, 2)
            epsilon = rng.uniform(0.02, 0.5)
            angle = rng.uniform(0, 0.4)
            m = np.outer(a, a) + epsilon * np.exp(1j*alpha) * np.outer(b, b)
            _, masses, vh = np.linalg.svd(m)
            assert masses[1] > 1e-10
            c, s = np.cos(angle), np.sin(angle)*np.exp(1j*phase)
            correction = np.array([[c, s, 0], [-s.conjugate(), c, 0], [0, 0, 1]])
            pmns_null = correction @ vh[-1].conj()
            max_error = max(max_error, masses[-1], np.linalg.norm(m @ kernel),
                            abs(abs(pmns_null[2])**2 - 1/6))
    if max_error >= 1e-10:
        raise RuntimeError(f"CSD2 control failed: {max_error}")
    return max_error


def phase_cosine(solar, atmospheric, reactor):
    interference = 2*np.sqrt(solar*(1-solar)*atmospheric*(1-atmospheric)*reactor)
    return (solar*atmospheric + (1-solar)*(1-atmospheric)*reactor - 1/6) / interference


if __name__ == "__main__":
    error = control()
    centre = float(np.degrees(np.arccos(phase_cosine(0.3088, 0.470, 0.02248))))
    limits = [(0.2893, 0.3295), (0.435, 0.584), (0.02064, 0.02418)]
    grid = np.meshgrid(*(np.linspace(lo, hi, 41) for lo, hi in limits), indexing="ij")
    values = phase_cosine(*grid)
    physical = (abs(values) <= 1)
    phases = np.degrees(np.arccos(values[physical]))
    print(json.dumps({
        "max_control_error": float(error),
        "centre_degrees": [centre, 360-centre],
        "mesh_range_degrees": [[float(phases.min()), float(phases.max())],
                               [360-float(phases.max()), 360-float(phases.min())]],
        "physical_mesh_fraction": float(np.mean(physical)),
    }, indent=2))
