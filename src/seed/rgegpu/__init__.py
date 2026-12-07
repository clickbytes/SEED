"""Batched Standard Model running: many draws at once, on the GPU (rgegpu.dll) or with numpy on the CPU.

The beta function of record stays in experiments/2026-12-07-iter134/rge134.py; the CUDA kernel is generated from it
(gen_kernel.py), and the matching at M_t is taken unchanged from experiments/2026-12-07-iter146/match146.py (start).
Rule of use (docs/compute.md): float32 runs are a search only; every number that enters a record is recomputed in
float64 (on the GPU or the CPU), and the float64 GPU path is checked against the CPU path by tests/test_rgegpu.py.
"""
from __future__ import annotations

import ast
import ctypes
import importlib.util
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
DLL = HERE / "rgegpu.dll"
MPL = 1.22e19  # as match146.py

_rge = None
_lib = None


def load_rge134():
    """The module experiments/2026-12-07-iter134/rge134.py (beta, run, couplings)."""
    global _rge
    if _rge is None:
        path = REPO / "experiments" / "2026-12-07-iter134" / "rge134.py"
        spec = importlib.util.spec_from_file_location("rge134", path)
        _rge = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_rge)
    return _rge


def _function_from(path: Path, name: str, env: dict):
    """Take one top-level function from a script without running the script."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    ns = dict(env)
    exec(compile(ast.Module(body=[node], type_ignores=[]), str(path), "exec"), ns)
    return ns[name]


_start = None


def start(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0) -> np.ndarray:
    """Couplings at mu = M_t, shape (n, 5), from match146.start (Buttazzo et al. eqs. 55-60), vectorised."""
    global _start
    if _start is None:
        _start = _function_from(REPO / "experiments" / "2026-12-07-iter146" / "match146.py", "start",
                                {"math": math, "np": np, "r": load_rge134()})
    args = np.broadcast_arrays(*(np.asarray(a, dtype=float) for a in (Mt, Mh, a3, MW, dlam, dyt)))
    return np.atleast_2d(_start(*args).T.reshape(-1, 5))


def gpu():
    """The loaded DLL, or None if it is not built or no GPU answers."""
    global _lib
    if _lib is None and DLL.exists():
        try:
            lib = ctypes.CDLL(str(DLL))
            P = ctypes.POINTER(ctypes.c_double)
            lib.rge_run.argtypes = [ctypes.c_int, P, P, P, ctypes.c_int, ctypes.c_int, ctypes.c_int, P]
            lib.rge_run.restype = ctypes.c_int
            lib.rge_error.restype = ctypes.c_char_p
            buf = ctypes.create_string_buffer(256)
            if lib.rge_device(buf, 256) == 0:
                lib.device = buf.value.decode()
                _lib = lib
        except OSError:
            _lib = None
    return _lib


def _cpu(x0, t0, t1, steps, loops):
    r = load_rge134()
    x = x0.T.copy()
    h = (t1 - t0) / steps
    lmin, tmin, tcross = x[4].copy(), t0.copy(), np.full(len(t0), np.nan)
    for s in range(steps):
        k1 = r.beta(x, loops); k2 = r.beta(x + h / 2 * k1, loops); k3 = r.beta(x + h / 2 * k2, loops); k4 = r.beta(x + h * k3, loops)
        lprev = x[4]
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t = t0 + (s + 1) * h
        low = x[4] < lmin
        lmin = np.where(low, x[4], lmin); tmin = np.where(low, t, tmin)
        new = np.isnan(tcross) & (lprev >= 0) & (x[4] < 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            tcross = np.where(new, t - h * x[4] / (x[4] - lprev), tcross)
    return np.column_stack([x.T, lmin, tmin, tcross])


def run(x0, mu0, mu1=MPL, steps=800, loops=3, precision=64, device="auto") -> dict:
    """Run every draw of x0 (shape (n, 5): g1^2, g2^2, g3^2, yt^2, lambda) from mu0 to mu1 (GeV; scalars or arrays).

    Returns arrays: x (n, 5) at mu1, lam_min, mu_min (where lambda is smallest), mu_cross (first scale where lambda
    turns negative, NaN if never), and the device used. device: 'auto', 'gpu' or 'cpu'. precision: 64 (float64);
    32 (float32, GPU only); 48 (mixed, GPU only: the state in float64, the beta function in float32)."""
    x0 = np.ascontiguousarray(np.atleast_2d(np.asarray(x0, dtype=float)))
    n = len(x0)
    t0 = np.ascontiguousarray(np.broadcast_to(2 * np.log(np.asarray(mu0, dtype=float)), (n,)), dtype=float)
    t1 = np.ascontiguousarray(np.broadcast_to(2 * np.log(np.asarray(mu1, dtype=float)), (n,)), dtype=float)
    lib = gpu() if device in ("auto", "gpu") else None
    if device == "gpu" and lib is None:
        raise RuntimeError(f"no GPU path: build {DLL} with build.bat")
    if lib is not None:
        out = np.empty((n, 8))
        P = ctypes.POINTER(ctypes.c_double)
        rc = lib.rge_run(n, x0.ctypes.data_as(P), t0.ctypes.data_as(P), t1.ctypes.data_as(P), int(steps), int(loops),
                         int(precision), out.ctypes.data_as(P))
        if rc:
            raise RuntimeError(lib.rge_error().decode())
        used = f"gpu {({64: 'float64', 32: 'float32', 48: 'mixed'})[int(precision)]}: {lib.device}"
    else:
        if precision != 64:
            raise ValueError("the CPU path runs in float64 only")
        out = _cpu(x0, t0, t1, int(steps), int(loops))
        used = "cpu float64 (numpy)"
    return {"x": out[:, :5], "lam_min": out[:, 5], "mu_min": np.exp(out[:, 6] / 2), "mu_cross": np.exp(out[:, 7] / 2),
            "device": used}
