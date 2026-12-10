"""Reproduce the registered two-observable information sensitivity calculation."""

import json
import math
from pathlib import Path


def main():
    frozen_path = Path(__file__).parent.parent / "2026-12-10-iter171" / "output-forecast.txt"
    model_width = json.loads(frozen_path.read_text())["primary"]["sigma"]
    results = []
    for measurement_width in (0, 0.015):
        x_width = math.hypot(model_width, measurement_width)
        x_bits = -math.log2(math.sqrt(2 * math.pi) * x_width)
        for trials in (1, 16, 512, 28800):
            trial_bits = math.log2(trials)
            conditional_width = 2 ** (-10 - trial_bits) / (2 * math.pi * x_width)
            for rho in (0, -0.9, 0.9):
                phase_width = conditional_width / math.sqrt(1 - rho**2)
                covariance = rho * phase_width * x_width
                determinant = x_width**2 * phase_width**2 - covariance**2
                net = -math.log2(2 * math.pi * math.sqrt(determinant)) - trial_bits
                if not math.isclose(net, 10, abs_tol=1e-12):
                    raise RuntimeError(f"Determinant control failed for {trials=}, {rho=}")
            results.append({
                "future_x_width": measurement_width,
                "trials": trials,
                "phase_conditional_width_degrees_at_threshold": 360 * conditional_width,
                "additional_independent_three_bit_coordinates": math.floor(
                    (10 + trial_bits - x_bits) / 3
                ) + 1,
            })
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
