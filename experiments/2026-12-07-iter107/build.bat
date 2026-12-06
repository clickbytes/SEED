@echo off
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
nvcc -Xcompiler "/Zc:preprocessor" -O3 -std=c++17 -arch=sm_86 -o meter_gpu.exe meter_gpu.cu
