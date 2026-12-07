// GPU benchmark: (1) peak FMA throughput in float32 and float64; (2) batched RK4 running, float64 and float32.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cuda_runtime.h>
#include "toy_rge.h"

#define CK(x) do { cudaError_t e = (x); if (e != cudaSuccess) { printf("CUDA error %s at %d\n", cudaGetErrorString(e), __LINE__); exit(1); } } while (0)

template <typename T>
__global__ void fma_peak(T *out, int iters) {
    T a0 = threadIdx.x * (T)1e-7, a1 = a0 + 1, a2 = a0 + 2, a3 = a0 + 3, a4 = a0 + 4, a5 = a0 + 5, a6 = a0 + 6, a7 = a0 + 7;
    const T b = (T)0.999999, c = (T)1e-6;
    for (int i = 0; i < iters; ++i) {
        a0 = a0 * b + c; a1 = a1 * b + c; a2 = a2 * b + c; a3 = a3 * b + c;
        a4 = a4 * b + c; a5 = a5 * b + c; a6 = a6 * b + c; a7 = a7 * b + c;
    }
    out[blockIdx.x * blockDim.x + threadIdx.x] = a0 + a1 + a2 + a3 + a4 + a5 + a6 + a7;
}

template <typename T>
__global__ void rge_kernel(T *out, unsigned long long n, int steps) {
    unsigned long long i = blockIdx.x * (unsigned long long)blockDim.x + threadIdx.x;
    if (i < n) out[i] = run_draw<T>(i, steps);
}

template <typename T>
double peak(const char *name) {
    const int blocks = 48 * 16, threads = 256, iters = 1 << 14;
    T *d; CK(cudaMalloc(&d, sizeof(T) * blocks * threads));
    fma_peak<T><<<blocks, threads>>>(d, 16); CK(cudaDeviceSynchronize());
    cudaEvent_t a, b; cudaEventCreate(&a); cudaEventCreate(&b);
    cudaEventRecord(a);
    fma_peak<T><<<blocks, threads>>>(d, iters);
    cudaEventRecord(b); CK(cudaEventSynchronize(b));
    float ms; cudaEventElapsedTime(&ms, a, b);
    double tflops = 2.0 * 8.0 * iters * (double)blocks * threads / (ms * 1e-3) / 1e12;
    printf("peak FMA %-7s: %8.3f TFLOPS (%.1f ms)\n", name, tflops, ms);
    cudaFree(d);
    return tflops;
}

template <typename T>
void rge(const char *name, unsigned long long n, int steps, std::vector<double> &res) {
    T *d; CK(cudaMalloc(&d, sizeof(T) * n));
    rge_kernel<T><<<(unsigned)((n + 255) / 256), 256>>>(d, 1024, steps); CK(cudaDeviceSynchronize());
    cudaEvent_t a, b; cudaEventCreate(&a); cudaEventCreate(&b);
    cudaEventRecord(a);
    rge_kernel<T><<<(unsigned)((n + 255) / 256), 256>>>(d, n, steps);
    cudaEventRecord(b); CK(cudaEventSynchronize(b));
    float ms; cudaEventElapsedTime(&ms, a, b);
    std::vector<T> h(n); CK(cudaMemcpy(h.data(), d, sizeof(T) * n, cudaMemcpyDeviceToHost));
    res.assign(h.begin(), h.end());
    double neg = 0, mean = 0;
    for (auto v : res) { neg += v < 0; mean += v; }
    printf("RK4 running %-7s: %llu draws x %d steps in %8.1f ms -> %.2e draws/s; mean lambda(M_Pl) %+.8f, negative %.4f\n",
           name, n, steps, ms, n / (ms * 1e-3), mean / n, neg / n);
    cudaFree(d);
}

int main(int argc, char **argv) {
    unsigned long long n = argc > 1 ? strtoull(argv[1], 0, 10) : 1000000ULL;
    int steps = argc > 2 ? atoi(argv[2]) : 1000;
    cudaDeviceProp p; CK(cudaGetDeviceProperties(&p, 0));
    printf("device: %s, %d SMs, %.1f GB\n", p.name, p.multiProcessorCount, p.totalGlobalMem / 1e9);
    double f32 = peak<float>("float32"), f64 = peak<double>("float64");
    printf("float64 / float32 = 1/%.0f\n", f32 / f64);
    std::vector<double> r64, r32;
    rge<double>("float64", n, steps, r64);
    rge<float>("float32", n, steps, r32);
    double md = 0;
    for (size_t i = 0; i < r64.size(); ++i) md = fmax(md, fabs(r64[i] - r32[i]));
    printf("max |float32 - float64| in lambda(M_Pl): %.2e\n", md);
    printf("draw 0..2 float64: %.10f %.10f %.10f\n", r64[0], r64[1], r64[2]);
    return 0;
}
