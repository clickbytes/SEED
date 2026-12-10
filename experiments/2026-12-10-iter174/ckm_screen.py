"""Reproduce the two-quark-rotation continuation of the SU(5) screen."""

import json
import math
import runpy
from pathlib import Path

import numpy as np


def rotation(a, phase, i, j):
    matrix = np.eye(3, dtype=complex)
    matrix[i, i] = matrix[j, j] = math.cos(a)
    matrix[i, j] = math.sin(a) * np.exp(1j * phase)
    matrix[j, i] = -matrix[i, j].conjugate()
    return matrix


def matrix_control():
    rng = np.random.default_rng(17401)
    max_error = 0.0
    for _ in range(4096):
        u, d, w = rng.uniform(0.03, 1.4, 3)
        p, q, z = rng.uniform(0, 2 * math.pi, 3)
        diagonal = np.diag(np.exp(1j * rng.uniform(0, 2 * math.pi, 3)))
        ckm = (rotation(u, p, 0, 1).conj().T @ diagonal
               @ rotation(w, z, 1, 2) @ rotation(d, q, 0, 1))
        max_error = max(max_error, abs(abs(ckm[2, 0] / ckm[2, 1]) - math.tan(d)))
    if max_error >= 1e-10:
        raise RuntimeError(f"Failed CKM control: {max_error}")
    return max_error


if __name__ == "__main__":
    prior = Path(__file__).parent.parent / "2026-12-10-iter173" / "su5_screen.py"
    sine = [t / math.hypot(1, t) for t in (0.2082, 0.2016, 0.2148)]
    error = matrix_control()
    rows = runpy.run_path(str(prior))["screen"](*sine)
    print(json.dumps({"max_ckm_control_error": error, "rows": rows}, indent=2))
