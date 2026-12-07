@echo off
rem Builds peak.exe (GPU: peak FMA throughput and the one-loop toy running) and toy_cpu.exe (the same toy on all CPU threads).
rem Not committed. Needs the CUDA toolkit, Visual Studio 2022 build tools and MinGW g++ (Strawberry Perl ships one).
cd /d "%~dp0"
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
nvcc -O3 -arch=sm_86 -o peak.exe peak.cu
g++ -O3 -march=native -fopenmp -o toy_cpu.exe toy_cpu.cpp
