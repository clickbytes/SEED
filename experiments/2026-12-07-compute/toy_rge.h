/* Benchmark only (not physics of record): one-loop SM running of (g', g2, g3, yt, lambda) from M_t to M_Pl,
   one RK4 integration per parameter draw. Same code for the GPU (CUDA) and the CPU (OpenMP). */
#ifndef RGE_H
#define RGE_H
#ifdef __CUDACC__
#define HD __host__ __device__
#else
#define HD
#endif

#define K16PI2 (1.0 / (16.0 * 3.14159265358979323846 * 3.14159265358979323846))

template <typename T>
HD inline void rhs(const T *y, T *d) {
    T g1 = y[0], g2 = y[1], g3 = y[2], yt = y[3], la = y[4];
    T g12 = g1 * g1, g22 = g2 * g2, g32 = g3 * g3, yt2 = yt * yt;
    T k = (T)K16PI2;
    d[0] = k * (T)(41.0 / 6.0) * g12 * g1;
    d[1] = k * (T)(-19.0 / 6.0) * g22 * g2;
    d[2] = k * (T)(-7.0) * g32 * g3;
    d[3] = k * yt * ((T)4.5 * yt2 - (T)8.0 * g32 - (T)2.25 * g22 - (T)(17.0 / 12.0) * g12);
    T s = g22 + g12;
    d[4] = k * ((T)24.0 * la * la - (T)6.0 * yt2 * yt2 + (T)12.0 * la * yt2 - (T)3.0 * la * ((T)3.0 * g22 + g12)
                + (T)0.375 * ((T)2.0 * g22 * g22 + s * s));
}

/* hash -> uniform in [0,1) */
HD inline double u01(unsigned long long i, unsigned long long salt) {
    unsigned long long z = i * 0x9E3779B97F4A7C15ULL + salt;
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    z ^= z >> 31;
    return (double)(z >> 11) * (1.0 / 9007199254740992.0);
}

/* integrate draw i; returns lambda at M_Pl */
template <typename T>
HD inline T run_draw(unsigned long long i, int steps) {
    T y[5], k1[5], k2[5], k3[5], k4[5], tmp[5];
    y[0] = (T)0.3583;
    y[1] = (T)0.6477;
    y[2] = (T)(1.155 + 0.02 * u01(i, 1));
    y[3] = (T)(0.925 + 0.035 * u01(i, 2));
    y[4] = (T)(0.120 + 0.015 * u01(i, 3));
    const T h = (T)(38.8 / steps);
    for (int s = 0; s < steps; ++s) {
        rhs<T>(y, k1);
        for (int j = 0; j < 5; ++j) tmp[j] = y[j] + (T)0.5 * h * k1[j];
        rhs<T>(tmp, k2);
        for (int j = 0; j < 5; ++j) tmp[j] = y[j] + (T)0.5 * h * k2[j];
        rhs<T>(tmp, k3);
        for (int j = 0; j < 5; ++j) tmp[j] = y[j] + h * k3[j];
        rhs<T>(tmp, k4);
        for (int j = 0; j < 5; ++j) y[j] += h / (T)6.0 * (k1[j] + (T)2.0 * k2[j] + (T)2.0 * k3[j] + k4[j]);
    }
    return y[4];
}
#endif
