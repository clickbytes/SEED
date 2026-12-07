# Compute: the machine, the batched running engine, and the rule for reduced precision

Written 2026-12-07 at the owner's request: "for the seed research you may use every resource of this computer ... the 3070 Ti looks promising", then "go ahead, optimise further". This page says what the machine offers, what the GPU engine for the Standard Model running does, how it was checked, and when its fast modes may be used. It sits under [`framework-core.md`](framework-core.md) as a domain page (layer L2).

## 1. The machine (measured 2026-12-07)

| resource | value | note |
|---|---|---|
| GPU | NVIDIA RTX 3070 Ti, 8 GB, 48 SMs, sm_86; CUDA toolkit 13.4 | measured peak, two runs: float32 13.8 to 17.8 TFLOPS, float64 0.26 TFLOPS (1/53 to 1/67 of float32; [`output-peak.txt`](../experiments/2026-12-07-compute/output-peak.txt)) |
| CPU | Intel i5-12600K, 10 cores, 16 threads | |
| memory | 128 GB | about 96 GB free in use |
| disk | D: 476 GB free; C: 14 GB free | large outputs go to D:, never to C: |
| compilers | Visual Studio 2022 (MSVC, used by nvcc), MinGW g++ and gfortran with OpenMP | iteration 107 used the same tool chain |
| Python | the project's `.venv` (Python 3.14: numpy, sympy, mpmath) | no scipy, no GPU array library; none is needed |

The GPU is a gaming card: it is fast in float32 and slow in float64. The engine below uses that with a mixed mode.

## 2. The engine `seed.rgegpu`

What it does: runs the five couplings (g1², g2², g3², y_t², λ) from a scale μ0 to μ1 for many draws at once, by RK4 in t = ln μ², exactly as `rge134.run`. Per draw it returns the couplings at μ1, the smallest λ on the path and where it occurs, and the first scale where λ turns negative (the instability scale).

| file | role |
|---|---|
| `experiments/2026-12-07-iter134/rge134.py` | the beta function of record (Buttazzo et al., three loops); unchanged |
| `experiments/2026-12-07-iter146/match146.py` | the matching at M_t (`start`); taken unchanged, without running the script |
| `src/seed/rgegpu/gen_kernel.py` | writes `beta.cuh` by calling `rge134.beta` with sympy symbols: nothing is transcribed by hand |
| `src/seed/rgegpu/rge_gpu.cu`, `build.bat` | the CUDA kernel and the DLL (`rgegpu.dll`, not committed) |
| `src/seed/rgegpu/__init__.py` | `start(...)`, `run(x0, mu0, mu1, steps, loops, precision, device)`; a numpy path for the CPU when no DLL is built |
| `tests/test_rgegpu.py` | the checks of section 3 |

Use:

```python
from seed import rgegpu as G
x0 = G.start(Mt, Mh, alpha_s, MW)                        # arrays of any length
out = G.run(x0, Mt, steps=200, precision=48)            # float64 64, mixed 48, float32 32
out["x"][:, 4], out["mu_cross"], out["device"]          # lambda(M_Pl), instability scale, what ran
```

Build: `src\seed\rgegpu\build.bat`. After any change to `rge134.py`: `python -m seed.rgegpu.gen_kernel`, then build.

## 3. How it was checked (instrument control)

Recorded in [`output-check-engine.txt`](../experiments/2026-12-07-compute/output-check-engine.txt), from [`check_engine.py`](../experiments/2026-12-07-compute/check_engine.py); the fixed part is repeated by `tests/test_rgegpu.py` on every test run.

| check | result |
|---|---|
| the reference point of Buttazzo et al. (M_t 173.34, M_h 125.15, α_s 0.1184): λ(M_Pl), paper −0.0143 | −0.014361 on the GPU, the CPU and `rge134.run`, identical to 15 digits |
| GPU float64 against `rge134.run`, single draws | relative difference 1.4 × 10⁻¹⁵ |
| GPU float64 against the numpy path, 2,000 random draws, one to three loops | at most 6 × 10⁻¹² relative; the same draws cross zero |
| generated CUDA source against `rge134.beta`, evaluated in Python | equal to 10⁻¹² relative at every loop order (test) |
| step count, float64, against 6,400 steps | λ(M_Pl) error 1.4 × 10⁻⁸ at 100 steps, 8.7 × 10⁻¹⁰ at 200, 3.3 × 10⁻¹² at 800 |
| mixed mode against float64 | λ(M_Pl) error at most 9 × 10⁻⁹ at 200 steps or more |
| float32 against float64 | λ(M_Pl) error at most 5 × 10⁻⁷ |

For scale: the matching uncertainty on λ(M_t) is ±0.0003 (iteration 146). Even float32 is 600 times below it; the mixed mode is 30,000 times below.

## 4. Speed (three loops, 200 steps)

From the recorded run ([`output-check-engine.txt`](../experiments/2026-12-07-compute/output-check-engine.txt)); a first run the same day gave 557,000, 5.7 million and 11.5 million for the three GPU paths. Timings vary with the GPU clock and the load of the machine.

| path | draws per second | against `rge134.run` |
|---|---|---|
| `rge134.run`, one draw at a time | 42 | 1 |
| numpy path, CPU | 3,000 | about 70 |
| GPU float64 | 645,000 | about 15,000 |
| GPU mixed | 5,300,000 | about 125,000 |
| GPU float32 | 10,700,000 | about 255,000 |

A null with ten million draws through the full three-loop running takes about two seconds in the mixed mode. For comparison on the one-loop toy ([`output-toy-cpu.txt`](../experiments/2026-12-07-compute/output-toy-cpu.txt)): the GPU in float64 is about 2.2 times faster than all 16 CPU threads, and float32 is about 75 times faster than float64.

## 5. Rules of use

1. **Float32 and mixed runs are a search.** Every number that enters a record (probe, report, row of the envelope) is recomputed in float64, on the GPU or the CPU, and the run states which path produced it (`out["device"]`).
2. **200 steps** are enough for λ(M_Pl) at any precision used here; a record states its step count. Iteration 146 used 800.
3. **Compute does not move the stopping rule.** A wider scan is more tries: the family size of every scan enters the bit count (`seed-framework.md`, iteration 155). The engine makes planned nulls larger and cheaper; it does not license unplanned searches.
4. **What the GPU does not speed up:** symbolic work in sympy (iteration 139 is bound to the CPU; its 16 threads are the resource there), and reading the literature (S1, S3, S7).
5. The DLL is built per machine and not committed. Without it every call falls back to the numpy path, and the GPU tests are skipped.

## 6. Where the numbers come from

| numbers | source |
|---|---|
| the machine (section 1) | system queries of 2026-12-07 (`nvidia-smi`, Windows system information, `pip list`); the GPU peak from [`peak.cu`](../experiments/2026-12-07-compute/peak.cu) |
| checks (section 3) and speed (section 4) | [`check_engine.py`](../experiments/2026-12-07-compute/check_engine.py) and its output; `tests/test_rgegpu.py` |
| GPU against CPU threads | the one-loop toy, [`peak.cu`](../experiments/2026-12-07-compute/peak.cu) and [`toy_cpu.cpp`](../experiments/2026-12-07-compute/toy_cpu.cpp); not physics of record |

How to rerun everything: [`experiments/2026-12-07-compute/README.md`](../experiments/2026-12-07-compute/README.md).
