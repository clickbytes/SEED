"""Reproduce the two-family SU(5) interval screen."""

import json
import math

import numpy as np


ROWS = [(-0.5, -1.5, -3), (-0.5, 1.5, -3), (-0.5, 6, 6), (1, -3, 6)]
OBSERVED = (10.25, 10.91)


def entries(r, s):
    b = np.sqrt(r**2 * (1 - s**2) + s**2)
    bp = r / b
    c = np.sqrt(1 + r**2 - b**2 - bp**2)
    return b, bp, c


def double_ratio(trace, p, r):
    return (trace + np.sqrt(np.maximum(0, trace**2 - 4 * (p*r)**2))) / (2 * p)


def screen(s_center, s0, s1):
    rng = np.random.default_rng(17301)
    r0, r1 = (math.tan(0.2205 + k * 0.0012)**2 for k in (-3, 3))
    r = np.r_[math.tan(0.2205)**2, rng.uniform(r0, r1, 4096)]
    s = np.r_[s_center, rng.uniform(s0, s1, 4096)]
    b, bp, c = entries(r, s)
    zero = np.zeros_like(b)
    down = np.stack((zero, b, bp, c), axis=-1).reshape(-1, 2, 2)
    left, masses, _ = np.linalg.svd(down)
    np.testing.assert_allclose(masses[:, 1] / masses[:, 0], r, atol=1e-12, rtol=0)
    np.testing.assert_allclose(abs(left[:, 0, 0]), s, atol=1e-12, rtol=0)
    low_b, high_b = entries(r0, s0)[0], entries(r1, s1)[0]
    low_bp, high_bp = r0 / high_b, r1 / low_b
    low_c_sq = 1 + r0**2 - high_b**2 - high_bp**2
    high_c_sq = 1 + r1**2 - low_b**2 - low_bp**2

    results = []
    for beta, beta_prime, gamma in ROWS:
        e = np.stack((zero, beta_prime * bp, beta * b, gamma * c), axis=-1).reshape(-1, 2, 2)
        e_left, e_masses, _ = np.linalg.svd(e)
        p = abs(beta * beta_prime)
        computed = double_ratio(np.sum(e**2, axis=(1, 2)), p, r)
        np.testing.assert_allclose(computed, r * e_masses[:, 0] / e_masses[:, 1],
                                   atol=1e-12, rtol=0)
        np.testing.assert_allclose(np.prod(e_masses, axis=1), p * r, atol=1e-12, rtol=0)
        low_t = beta**2 * low_b**2 + beta_prime**2 * low_bp**2 + gamma**2 * low_c_sq
        high_t = beta**2 * high_b**2 + beta_prime**2 * high_bp**2 + gamma**2 * high_c_sq
        lower = float(double_ratio(low_t, p, r1))
        upper = float(double_ratio(high_t, p, r0))
        assert np.all((computed >= lower) & (computed <= upper))
        angle_sine = abs(e_left[0, 0, 0])
        tan13_sq = 0.0833 / (1 + math.sqrt(1 - 0.0833))**2
        # tan(theta_e) <= |H12|/(H22-H11) for H=E E^T and positive gap.
        gap = beta**2 * low_b**2 + gamma**2 * low_c_sq - beta_prime**2 * high_bp**2
        max_offdiag = abs(beta_prime * gamma) * high_bp * math.sqrt(high_c_sq)
        t_low = 0.0833 - 3 * 0.0022
        min_tan13_sq = t_low / (1 + math.sqrt(1-t_low))**2
        min_atmospheric = min_tan13_sq * (max(gap, 0) / max_offdiag)**2
        results.append({
            "clebsches": [beta, beta_prime, gamma],
            "double_ratio": float(computed[0]),
            "box": [lower, upper],
            "overlaps": lower <= OBSERVED[1] and upper >= OBSERVED[0],
            "fractional_correction": float(10.58 / computed[0] - 1),
            "diagnostic_sin2_atmospheric": float(tan13_sq * (1-angle_sine**2) / angle_sine**2),
            "lower_atmospheric_box_bound": float(min_atmospheric),
        })
    return results


if __name__ == "__main__":
    print(json.dumps(screen(0.2251, 0.2251 - 3 * 0.0008, 0.2251 + 3 * 0.0008), indent=2))
