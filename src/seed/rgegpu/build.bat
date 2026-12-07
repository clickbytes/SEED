@echo off
rem Builds rgegpu.dll (not committed). Needs the CUDA toolkit and Visual Studio 2022 build tools, as iteration 107.
rem Regenerate beta.cuh first if rge134.py changed: python -m seed.rgegpu.gen_kernel
cd /d "%~dp0"
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
nvcc -O3 -std=c++17 -arch=sm_86 --shared -o rgegpu.dll rge_gpu.cu
