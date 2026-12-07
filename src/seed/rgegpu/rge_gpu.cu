// Batched Standard Model running on the GPU: one RK4 integration per draw, in t = ln(mu^2), as rge134.run.
// Built as a DLL (build.bat) and called from Python through ctypes (seed/rgegpu/__init__.py).
// Per draw, input: x0[5] = (g1^2, g2^2, g3^2, yt^2, lambda), t0, t1. Output, 8 values: x(t1)[5], the smallest lambda on
// the path, the t where it occurs, the first t where lambda turns negative (linear between steps; NaN if never).
#include <cstdio>
#include <cstring>
#include <cmath>
#include <cuda_runtime.h>
#include "beta.cuh"

#define EXPORT extern "C" __declspec(dllexport)

static char g_err[512] = "";

template <typename T, int LOOPS>
__device__ inline void beta(const T *x, T *d) {
    if (LOOPS == 1) beta1<T>(x, d);
    else if (LOOPS == 2) beta2<T>(x, d);
    else beta3<T>(x, d);
}

// T: the state and the RK4 update; B: the beta function. (double, double) float64; (float, float) float32;
// (double, float) mixed: the state is kept in double and only the beta function is evaluated in float.
template <typename T, typename B, int LOOPS>
__device__ inline void beta_as(const T *x, T *d) {
    B xb[5], db[5];
    for (int j = 0; j < 5; ++j) xb[j] = (B)x[j];
    beta<B, LOOPS>(xb, db);
    for (int j = 0; j < 5; ++j) d[j] = (T)db[j];
}

template <typename T, typename B, int LOOPS>
__global__ void run_kernel(int n, const double *x0, const double *t0, const double *t1, int steps, double *out) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= n) return;
    T x[5], k1[5], k2[5], k3[5], k4[5], y[5];
    for (int j = 0; j < 5; ++j) x[j] = (T)x0[5 * i + j];
    const double ta = t0[i];
    const T h = (T)((t1[i] - ta) / steps);
    double lmin = (double)x[4], tmin = ta, tcross = nan("");
    for (int s = 0; s < steps; ++s) {
        beta_as<T, B, LOOPS>(x, k1);
        for (int j = 0; j < 5; ++j) y[j] = x[j] + (T)0.5 * h * k1[j];
        beta_as<T, B, LOOPS>(y, k2);
        for (int j = 0; j < 5; ++j) y[j] = x[j] + (T)0.5 * h * k2[j];
        beta_as<T, B, LOOPS>(y, k3);
        for (int j = 0; j < 5; ++j) y[j] = x[j] + h * k3[j];
        beta_as<T, B, LOOPS>(y, k4);
        const T lprev = x[4];
        for (int j = 0; j < 5; ++j) x[j] += h / (T)6 * (k1[j] + (T)2 * k2[j] + (T)2 * k3[j] + k4[j]);
        const double t = ta + (double)(s + 1) * (double)h;
        if ((double)x[4] < lmin) { lmin = (double)x[4]; tmin = t; }
        if (isnan(tcross) && lprev >= (T)0 && x[4] < (T)0)
            tcross = t - (double)h * (double)x[4] / (double)(x[4] - lprev);
    }
    double *o = out + 8 * (size_t)i;
    for (int j = 0; j < 5; ++j) o[j] = (double)x[j];
    o[5] = lmin; o[6] = tmin; o[7] = tcross;
}

template <typename T, typename B>
static void launch(int loops, int n, const double *x0, const double *t0, const double *t1, int steps, double *out) {
    int b = 128, g = (n + b - 1) / b;
    if (loops == 1) run_kernel<T, B, 1><<<g, b>>>(n, x0, t0, t1, steps, out);
    else if (loops == 2) run_kernel<T, B, 2><<<g, b>>>(n, x0, t0, t1, steps, out);
    else run_kernel<T, B, 3><<<g, b>>>(n, x0, t0, t1, steps, out);
}

#define CK(x) do { cudaError_t e_ = (x); if (e_ != cudaSuccess) { snprintf(g_err, sizeof g_err, "%s (line %d)", cudaGetErrorString(e_), __LINE__); goto fail; } } while (0)

// precision: 64 double; 32 float; 48 mixed (double state, float beta). Returns 0 on success.
EXPORT int rge_run(int n, const double *x0, const double *t0, const double *t1, int steps, int loops, int precision, double *out) {
    const int CHUNK = 1 << 21;
    double *dx = nullptr, *dt0 = nullptr, *dt1 = nullptr, *dout = nullptr;
    int m = n < CHUNK ? n : CHUNK;
    if (n <= 0) return 0;
    CK(cudaMalloc(&dx, sizeof(double) * 5 * m));
    CK(cudaMalloc(&dt0, sizeof(double) * m));
    CK(cudaMalloc(&dt1, sizeof(double) * m));
    CK(cudaMalloc(&dout, sizeof(double) * 8 * m));
    for (int a = 0; a < n; a += CHUNK) {
        int k = n - a < CHUNK ? n - a : CHUNK;
        CK(cudaMemcpy(dx, x0 + 5 * (size_t)a, sizeof(double) * 5 * k, cudaMemcpyHostToDevice));
        CK(cudaMemcpy(dt0, t0 + a, sizeof(double) * k, cudaMemcpyHostToDevice));
        CK(cudaMemcpy(dt1, t1 + a, sizeof(double) * k, cudaMemcpyHostToDevice));
        if (precision == 32) launch<float, float>(loops, k, dx, dt0, dt1, steps, dout);
        else if (precision == 48) launch<double, float>(loops, k, dx, dt0, dt1, steps, dout);
        else launch<double, double>(loops, k, dx, dt0, dt1, steps, dout);
        CK(cudaGetLastError());
        CK(cudaMemcpy(out + 8 * (size_t)a, dout, sizeof(double) * 8 * k, cudaMemcpyDeviceToHost));
    }
    cudaFree(dx); cudaFree(dt0); cudaFree(dt1); cudaFree(dout);
    return 0;
fail:
    cudaFree(dx); cudaFree(dt0); cudaFree(dt1); cudaFree(dout);
    return 1;
}

EXPORT const char *rge_error() { return g_err; }

EXPORT int rge_device(char *buf, int len) {
    cudaDeviceProp p;
    if (cudaGetDeviceProperties(&p, 0) != cudaSuccess) return 1;
    snprintf(buf, len, "%s, %d SMs, %.1f GB, sm_%d%d", p.name, p.multiProcessorCount, p.totalGlobalMem / 1e9, p.major, p.minor);
    return 0;
}
