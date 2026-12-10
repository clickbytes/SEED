"""Reproduce the registered low-energy flavour sum-rule forecast (iteration 171)."""

import json
import math
from itertools import product

import numpy as np


# s = sin(theta_C), t = sin²(2 theta13). Frozen in docs/iterations/iter-171.md.
CABIBBO = (0.2251, 0.0008)
COMBINED = (0.0833, 0.0022)
GADOLINIUM = (0.0851, 0.0024)
NUFIT_61 = {
    "IC23_NO": (0.432, 0.587),
    "IC23_IO": (0.437, 0.590),
    "IC24_SK_NO": (0.435, 0.584),
    "IC24_SK_IO": (0.439, 0.584),
}


def forecast(s, t):
    """tan²(theta13) cot²(theta_C) on the small-theta13 branch."""
    return t / (1 + np.sqrt(1 - t)) ** 2 * (1 - s**2) / s**2


def prediction(reactor):
    s, ds = CABIBBO
    t, dt = reactor
    x = float(forecast(s, t))
    reactor_error = x * dt / (t * math.sqrt(1 - t))
    cabibbo_error = 2 * x * ds / (s * (1 - s**2))
    rectangles = {}
    for k in (1, 3):
        corners = [float(forecast(s + i * k * ds, t + j * k * dt))
                   for i, j in product((-1, 1), repeat=2)]
        rectangles[str(k)] = [min(corners), max(corners)]
    return {
        "sin2_theta23": x,
        "theta23_degrees": math.degrees(math.asin(math.sqrt(x))),
        "sigma_reactor": reactor_error,
        "sigma_cabibbo": cabibbo_error,
        "sigma": math.hypot(reactor_error, cabibbo_error),
        "rectangles": rectangles,
    }


def rotation12(angle, phase=0):
    c, s = math.cos(angle), math.sin(angle)
    z = np.exp(1j * phase)
    return np.array([[c, s*z, 0], [-s*z.conjugate(), c, 0], [0, 0, 1]])


def matrix_control():
    rng = np.random.default_rng(17101)
    worst = 0.0
    for _ in range(4096):
        e, a, b = rng.uniform(0.05, 1.45, 3)
        phase = rng.uniform(0, 2 * math.pi)
        c, s = math.cos(a), math.sin(a)
        r23 = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
        u = rotation12(-e, phase) @ r23 @ rotation12(b)
        s13_sq = abs(u[0, 2]) ** 2
        x_from_matrix = abs(u[1, 2]) ** 2 / (1 - s13_sq)
        x_from_rule = s13_sq / ((1 - s13_sq) * math.tan(e) ** 2)
        worst = max(worst, abs(x_from_rule - x_from_matrix))
    return float(worst)


def main():
    primary = prediction(COMBINED)
    sigma = primary["sigma"]
    rng = np.random.default_rng(17102)
    s = rng.normal(*CABIBBO, size=200000)
    t = rng.normal(*COMBINED, size=200000)
    simulated_sigma = float(np.std(forecast(s, t), ddof=1))
    matrix_error = matrix_control()
    relative_error = abs(simulated_sigma / sigma - 1)
    if matrix_error >= 1e-10 or relative_error >= 0.01:
        raise RuntimeError(f"Control failure: {matrix_error=}, {relative_error=}")
    low, high = primary["rectangles"]["3"]
    comparisons = {}
    for label, (start, end) in NUFIT_61.items():
        overlap = [max(low, start), min(high, end)]
        comparisons[label] = overlap if overlap[0] <= overlap[1] else None
    peak_bits = {
        str(width): math.log2(1 / (math.sqrt(2 * math.pi) * math.hypot(sigma, width)))
        for width in (0, 0.015)
    }
    results = {
        "matrix_max_absolute_error": matrix_error,
        "gaussian_simulated_sigma": simulated_sigma,
        "relative_difference_from_linear_sigma": relative_error,
        "primary": primary,
        "correlated_single_channel_sensitivity": prediction(GADOLINIUM),
        "overlap_with_nufit_three_sigma": comparisons,
        "three_error_rectangle_width": high - low,
        "optimistic_peak_gross_bits_uniform_x": peak_bits,
        "register_benchmark": any(interval is not None for interval in comparisons.values()),
    }
    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
