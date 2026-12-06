# Iteration 107: CUDA numerology meter

Needs an NVIDIA GPU (tested on an RTX 3070 Ti, 8 GB), the CUDA toolkit (13.4) and Visual Studio 2022 build tools on Windows.

```
cd experiments/2026-12-07-iter107
.\build.bat                      # builds meter_gpu.exe (not committed)
python validate107.py            # G1: GPU against CPU at 4 leaves
python run107.py 5               # 50 targets, up to 5 leaves
python run107.py 6               # 50 targets, up to 6 leaves (about one minute)
python chance107.py              # 200 random targets: chance matches and power (about four minutes)
python precise107.py             # precise subset against chance
python decode107.py              # recover formulas for the precise 6-leaf matches
```

Run with `PYTHONPATH=../../src`. The binary files `in-*.bin` and `out-*.bin` exchanged with the program are not committed.
`meter_gpu.exe` takes `in.bin out.bin [buffer size in millions of values]`; the format is in the header of `meter_gpu.cu`.
Level 5 has 25.5 million distinct values and takes about 0.4 GB; the candidate buffer is 120 million values (about 1 GB) and the sort needs as much again.
