# Compute checks (2026-12-07): the machine and the batched running engine

The numbers of [`docs/compute.md`](../../docs/compute.md) come from this folder. This folder holds tooling checks, not an iteration: it tests no hypothesis and has no probe row.

| file | what it measures | output |
|---|---|---|
| `peak.cu`, `toy_rge.h` | peak fused multiply-add throughput of the GPU in float32 and float64; a one-loop toy running (one RK4 integration per draw) in both precisions | `output-peak.txt` |
| `toy_cpu.cpp` | the same toy on all 16 CPU threads (OpenMP), for comparison | `output-toy-cpu.txt` |
| `check_engine.py` | the engine `seed.rgegpu` (three loops, from `rge134.py`): the Buttazzo reference point, GPU against the numpy path and `rge134.run`, error by step count and precision, speed | `output-check-engine.txt` |

The toy is not physics of record. Its one-loop coefficients are typed by hand, and its draws are uniform in narrow boxes. It only measures speed, and it checks that the GPU and the CPU agree on the same code. The first three draws agree to 10 digits.

## Run (PowerShell, from the repository root)

```
experiments\2026-12-07-compute\build.bat              # peak.exe and toy_cpu.exe (not committed)
src\seed\rgegpu\build.bat                             # rgegpu.dll for the engine (not committed)
experiments\2026-12-07-compute\peak.exe 1000000 1000
experiments\2026-12-07-compute\toy_cpu.exe 1000000 1000   # C:\Strawberry\c\bin first on PATH
.venv\Scripts\python.exe experiments/2026-12-07-compute/check_engine.py
```

Needs an NVIDIA GPU, the CUDA toolkit (13.4 here), Visual Studio 2022 build tools and MinGW g++.

## Variation between runs

Timings and the peak depend on the GPU clock and on what else runs on the machine. Two runs on 2026-12-07:
- peak float32: 17.8 and 13.8 TFLOPS;
- peak float64: 0.264 and 0.258 TFLOPS;
- engine speeds in float64, mixed and float32: 557,000, 5.68 million and 11.5 million draws per second in the first run, and 645,000, 5.27 million and 10.7 million in the recorded run.

Accuracies did not change between the runs.
