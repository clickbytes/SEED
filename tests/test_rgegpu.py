"""The batched running engine (seed.rgegpu): the CPU path against rge134, the generated CUDA source against rge134.beta,
and, where the DLL is built and a GPU answers, the GPU paths against the CPU path."""
from __future__ import annotations

import math
import re

import numpy as np
import pytest

from seed import rgegpu as G

r = G.load_rge134()


def _draws(n, seed=3):
    rng = np.random.default_rng(seed)
    Mt = rng.uniform(168, 178, n)
    return G.start(Mt, rng.uniform(123, 128, n), rng.uniform(0.114, 0.122, n), rng.uniform(80.3, 80.45, n)), Mt


def test_start_matches_scalar_matching():
    X, Mt = _draws(4)
    one = G.start(Mt[2], 125.2, 0.118, 80.37)
    assert one.shape == (1, 5)
    assert np.allclose(G.start(Mt, 125.2, 0.118, 80.37)[2], one[0], rtol=0, atol=1e-15)


def test_cpu_path_equals_rge134_run():
    X, Mt = _draws(3)
    got = G.run(X, Mt, steps=200, device="cpu")["x"]
    for i in range(3):
        ref = r.run(X[i], Mt[i], G.MPL, steps=200)
        assert np.allclose(got[i], ref, rtol=1e-13, atol=0)


def test_reference_point_of_buttazzo():
    # match146 gate M-G0: lambda(M_Pl) = -0.0143 at M_t 173.34, M_h 125.15, alpha_s 0.1184 (arXiv 1307.3536)
    x = G.run(G.start(173.34, 125.15, 0.1184, 80.384), 173.34, steps=200, device="cpu")
    assert abs(x["x"][0, 4] + 0.0143) < 0.001
    assert 1e9 < x["mu_cross"][0] < 1e11  # instability scale of order 10^10 GeV


def _cuh_as_python(loops):
    """Translate beta{loops} of beta.cuh into a Python function (the source is plain arithmetic)."""
    text = (G.HERE / "beta.cuh").read_text(encoding="utf-8")
    body = re.search(rf"void beta{loops}\(const T \*x, T \*d\) \{{\n(.*?)\n\}}", text, re.S).group(1)
    lines = ["def f(x):", "    d = [0.0] * 5"]
    for ln in body.splitlines():
        ln = ln.strip().rstrip(";")
        ln = ln.replace("const T G1 = x[0], G2 = x[1], G3 = x[2], Y = x[3], L = x[4]", "G1, G2, G3, Y, L = x")
        lines.append("    " + ln.replace("const T ", ""))
    lines.append("    return d")
    ns = {"T": float}
    exec("\n".join(lines), ns)
    return ns["f"]


@pytest.mark.parametrize("loops", [1, 2, 3])
def test_generated_cuda_beta_equals_rge134_beta(loops):
    f = _cuh_as_python(loops)
    X, _ = _draws(20, seed=loops)
    for x in X:
        a, b = np.array(f(list(x))), r.beta(x, loops)
        assert np.allclose(a, b, rtol=1e-12, atol=1e-18)


gpu = pytest.mark.skipif(G.gpu() is None, reason="rgegpu.dll not built or no GPU")


@gpu
def test_gpu_float64_equals_cpu():
    X, Mt = _draws(200)
    g = G.run(X, Mt, steps=200, device="gpu")
    c = G.run(X, Mt, steps=200, device="cpu")
    assert np.allclose(g["x"], c["x"], rtol=1e-10, atol=1e-15)
    assert np.array_equal(np.isnan(g["mu_cross"]), np.isnan(c["mu_cross"]))
    ok = ~np.isnan(c["mu_cross"])
    assert np.allclose(np.log(g["mu_cross"][ok]), np.log(c["mu_cross"][ok]), rtol=0, atol=1e-9)


@gpu
def test_gpu_reduced_precision_errors():
    X, Mt = _draws(500)
    ref = G.run(X, Mt, steps=200, device="gpu")["x"][:, 4]
    mixed = G.run(X, Mt, steps=200, precision=48, device="gpu")["x"][:, 4]
    f32 = G.run(X, Mt, steps=200, precision=32, device="gpu")["x"][:, 4]
    assert np.abs(mixed - ref).max() < 1e-7
    assert np.abs(f32 - ref).max() < 3e-6
