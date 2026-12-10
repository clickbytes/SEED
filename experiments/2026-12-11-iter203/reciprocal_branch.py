"""Reproduce the larger-root CSD2 atmospheric-angle exclusion."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
I = runpy.run_path(str(ROOT / "2026-12-11-iter194" / "interval_cp.py"))["Interval"]
GATE = runpy.run_path(str(ROOT / "2026-12-10-iter176" / "csd2_policy.py"))
RANGE = (0.0290, 0.0308)


def grid(lo, hi, column):
    edges = np.linspace(lo, hi, 129)
    if column:
        return I(edges[:-1, None], edges[1:, None])
    return I(edges[None, :-1], edges[None, 1:])


def larger_root(ratio, cosine):
    h = 6 * (1 + ratio) / ratio.sqrt() - 8 * cosine
    return (h + (h.square() - 400).sqrt()) / 50


def enclosure(ratio, cosine, alignment, reactor):
    epsilon = larger_root(ratio, cosine)
    trace = 4 + 25 * epsilon.square() + 8 * epsilon * cosine
    heavy = trace / (1 + ratio)
    norm_tau = 2 + 20 * epsilon.square() + 8 * epsilon * cosine if alignment == 0 else I(2)
    tau = (norm_tau / heavy - ratio * (I(5) / 6)) / (1 - ratio)
    return 1 - tau / (1 - reactor)


def verify(alignment, rng):
    ratio = rng.uniform(*RANGE, 4096)
    cosine = rng.uniform(-1, 1, 4096)
    h = 6 * (1 + ratio) / np.sqrt(ratio) - 8 * cosine
    epsilon = (h + np.sqrt(h**2 - 400)) / 50
    small = 8 / (h + np.sqrt(h**2 - 400))
    np.testing.assert_allclose(small * epsilon, 4 / 25, rtol=0, atol=1e-14)
    a = np.array([0, 1, -1])
    b = np.array(((1, 0, 2), (1, 2, 0))[alignment])
    m = np.outer(a, a) + (epsilon * np.exp(1j * np.arccos(cosine)))[:, None, None] * np.outer(b, b)
    _, singular, vh = np.linalg.svd(m)
    np.testing.assert_allclose((singular[:, 1] / singular[:, 0])**2, ratio, rtol=0, atol=1e-12)
    reactor = GATE["TARGET"][2]
    reference = 1 - abs(vh[:, 0, 2])**2 / (1 - reactor)
    bound = enclosure(I(ratio), I(cosine), alignment, I(reactor))
    np.testing.assert_allclose((bound.lo + bound.hi) / 2, reference, rtol=0, atol=1e-12)


if __name__ == "__main__":
    target, width = GATE["TARGET"], GATE["WIDTH"]
    reactor = I(target[2] - 2*width[2] - 1e-14, target[2] + 2*width[2] + 1e-14)
    gate = [float(target[1] - 2*width[1]), float(target[1] + 2*width[1])]
    ratio = grid(RANGE[0] - 1e-14, RANGE[1] + 1e-14, True)
    cosine = grid(-1, 1, False)
    rng = np.random.default_rng(20301)
    results = {}
    for alignment, name in enumerate(("102", "120")):
        verify(alignment, rng)
        bound = enclosure(ratio, cosine, alignment, reactor)
        endpoints = [float(bound.lo.min()), float(bound.hi.max())]
        results[name] = {"atmospheric_enclosure": endpoints,
                         "disjoint": endpoints[1] < gate[0] or endpoints[0] > gate[1]}
    print(json.dumps({"atmospheric_gate": gate, "results": results}, indent=2))
