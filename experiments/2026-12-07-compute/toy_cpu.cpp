// CPU benchmark: the same batched RK4 running in float64 with OpenMP over all threads.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <chrono>
#include <omp.h>
#include "toy_rge.h"

int main(int argc, char **argv) {
    unsigned long long n = argc > 1 ? strtoull(argv[1], 0, 10) : 1000000ULL;
    int steps = argc > 2 ? atoi(argv[2]) : 1000;
    std::vector<double> r(n);
    auto t0 = std::chrono::steady_clock::now();
#pragma omp parallel for schedule(static)
    for (long long i = 0; i < (long long)n; ++i) r[i] = run_draw<double>(i, steps);
    double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t0).count();
    double neg = 0, mean = 0;
    for (auto v : r) { neg += v < 0; mean += v; }
    printf("CPU %d threads float64: %llu draws x %d steps in %8.1f ms -> %.2e draws/s; mean lambda(M_Pl) %+.8f, negative %.4f\n",
           omp_get_max_threads(), n, steps, ms, n / (ms * 1e-3), mean / n, neg / n);
    printf("draw 0..2 float64: %.10f %.10f %.10f\n", r[0], r[1], r[2]);
    return 0;
}
