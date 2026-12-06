// CUDA version of the numerology meter's enumeration (src/seed/meter.py), double precision.
// in.bin : int32 nT, int32 nq, int32 K, int32 pad, double W, double targets[nT], double queries[nT*nq]
//          (queries are the random comparison numbers of each target, nq may be 0)
// out.bin: double E[nT][K][nq+1]: nearest relative error among values first built with exactly j leaves
//          (levels 1..K-1 stored whole, level K built inside the target's window); column 0 = the real target;
//          +inf when no value lies in the window. The cumulative minimum over j <= s is taken in Python.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
#include <thrust/device_vector.h>
#include <thrust/sort.h>
#include <thrust/unique.h>
#include <thrust/merge.h>
#include <thrust/binary_search.h>
#include <thrust/execution_policy.h>

typedef unsigned long long u64;
#define LO 1e-9
#define HI 1e12
#define TOL 5e-12

struct RelEq { __host__ __device__ bool operator()(double a, double b) const { return (b - a) < TOL * a; } };

struct PairArgs {
  const double *A; long nA; const double *B; long nB; bool same; long a0, a1;
  bool windowed; double lo, hi; double *out; u64 *cnt; u64 cap;
};

__device__ __forceinline__ void emit(const PairArgs &p, double v) {
  if (!(v > LO && v < HI)) return;
  if (p.windowed && !(v > p.lo && v < p.hi)) return;
  u64 pos = atomicAdd(p.cnt, 1ULL);
  if (pos < p.cap) p.out[pos] = v;
}
__device__ __forceinline__ void emit_pow(const PairArgs &p, double x, double y) {
  if (x != 1.0 && fabs(y * log(x)) < 27.0) emit(p, pow(x, y));
}
__global__ void gen_kernel(PairArgs p) {
  u64 total = (u64)(p.a1 - p.a0) * (u64)p.nB;
  for (u64 idx = (u64)blockIdx.x * blockDim.x + threadIdx.x; idx < total; idx += (u64)gridDim.x * blockDim.x) {
    long ia = p.a0 + (long)(idx / (u64)p.nB), ib = (long)(idx % (u64)p.nB);
    if (p.same && ib < ia) continue;
    double a = p.A[ia], b = p.B[ib];
    bool sym = p.same && ia == ib;
    emit(p, a + b); emit(p, a * b);
    if (a > b) emit(p, a - b); else if (b > a) emit(p, b - a);
    emit(p, a / b); emit(p, b / a);
    emit_pow(p, a, b);
    if (!sym) emit_pow(p, b, a);
  }
}
__global__ void nearest_kernel(const double *S, long n, const double *q, int nq, u64 *best) {
  int i = blockIdx.x * blockDim.x + threadIdx.x;
  if (i >= nq) return;
  double x = q[i];
  long lo = 0, hi = n;
  while (lo < hi) { long mid = (lo + hi) >> 1; if (S[mid] < x) lo = mid + 1; else hi = mid; }
  double e = INFINITY;
  if (lo < n) e = fabs(S[lo] - x) / x;
  if (lo > 0) e = fmin(e, fabs(S[lo - 1] - x) / x);
  atomicMin(&best[i], (u64)__double_as_longlong(e));
}
static void check(cudaError_t e, const char *what) { if (e != cudaSuccess) { fprintf(stderr, "CUDA error %s: %s\n", what, cudaGetErrorString(e)); exit(2); } }

typedef thrust::device_vector<double> DV;
static u64 CAP = 120000000ULL;
static double *g_buf; static u64 *g_cnt;

// run all pairs of (A, B) in chunks; the sink receives the sorted chunk
template <class Sink>
static void run_pairs(const DV &Ain, const DV &Bin, bool same, bool windowed, double lo, double hi, Sink sink) {
  const DV *A = &Ain, *B = &Bin;
  if (!same && A->size() < B->size()) std::swap(A, B);   // chunk over the longer array; the operator set is symmetric
  long nA = A->size(), nB = B->size();
  long rows = (long)std::max<u64>(1, CAP / (7ULL * (u64)nB));
  for (long a0 = 0; a0 < nA; a0 += rows) {
    long a1 = std::min(nA, a0 + rows);
    PairArgs p{thrust::raw_pointer_cast(A->data()), nA, thrust::raw_pointer_cast(B->data()), nB, same, a0, a1, windowed, lo, hi, g_buf, g_cnt, CAP};
    check(cudaMemset(g_cnt, 0, 8), "memset");
    gen_kernel<<<4096, 256>>>(p);
    check(cudaGetLastError(), "gen"); check(cudaDeviceSynchronize(), "gen sync");
    u64 n; check(cudaMemcpy(&n, g_cnt, 8, cudaMemcpyDeviceToHost), "cnt");
    if (n > CAP) { fprintf(stderr, "buffer overflow (%llu > %llu)\n", n, CAP); exit(3); }
    if (n == 0) continue;
    thrust::device_ptr<double> d(g_buf);
    thrust::sort(thrust::device, d, d + n);
    sink(d, (long)n);
  }
}

static void query(const double *S, long n, const DV &q, DV &best_dummy, u64 *best, int nq) {
  nearest_kernel<<<(nq + 255) / 256, 256>>>(S, n, thrust::raw_pointer_cast(q.data()), nq, best);
  check(cudaGetLastError(), "nearest");
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: meter_gpu in.bin out.bin [capacity_millions]\n"); return 1; }
  if (argc > 3) CAP = (u64)atoll(argv[3]) * 1000000ULL;
  FILE *f = fopen(argv[1], "rb"); if (!f) { fprintf(stderr, "no input\n"); return 1; }
  int hdr[4]; fread(hdr, 4, 4, f); int nT = hdr[0], nq = hdr[1], K = hdr[2];
  double W; fread(&W, 8, 1, f);
  std::vector<double> tg(nT), qs((size_t)nT * nq);
  fread(tg.data(), 8, nT, f); if (nq) fread(qs.data(), 8, qs.size(), f); fclose(f);
  check(cudaMalloc(&g_buf, CAP * 8), "malloc buf"); check(cudaMalloc((void **)&g_cnt, 8), "malloc cnt");

  // ---- levels 1..K-1 stored whole
  std::vector<DV> lev(K + 1);
  { std::vector<double> l1 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 3.14159265358979323846, 2.71828182845904523536}; std::sort(l1.begin(), l1.end()); lev[1] = DV(l1.begin(), l1.end()); }
  for (int k = 2; k <= K - 1; k++) {
    DV acc;
    for (int i = 1; i <= k / 2; i++) {
      run_pairs(lev[i], lev[k - i], i == k - i, false, 0, 0, [&](thrust::device_ptr<double> d, long n) {
        auto e = thrust::unique(thrust::device, d, d + n, RelEq());
        long m = e - d;
        if (acc.empty()) acc = DV(d, d + m);
        else {
          DV mg(acc.size() + m);
          thrust::merge(thrust::device, acc.begin(), acc.end(), d, d + m, mg.begin());
          auto e2 = thrust::unique(thrust::device, mg.begin(), mg.end(), RelEq());
          mg.resize(e2 - mg.begin()); acc.swap(mg);
        }
      });
    }
    lev[k].swap(acc);
    fprintf(stderr, "level %d: %zu distinct values\n", k, lev[k].size());
  }
  // ---- per target
  int stride = nq + 1;
  std::vector<double> out((size_t)nT * K * stride, INFINITY);
  for (int t = 0; t < nT; t++) {
    double lo = tg[t] * exp(-W), hi = tg[t] * exp(W);
    DV q(stride); { std::vector<double> h(stride); h[0] = tg[t]; for (int i = 0; i < nq; i++) h[i + 1] = qs[(size_t)t * nq + i]; thrust::copy(h.begin(), h.end(), q.begin()); }
    for (int j = 1; j <= K; j++) {
      u64 infbits; { double inf = INFINITY; memcpy(&infbits, &inf, 8); }
      std::vector<u64> init(stride, infbits);
      u64 *best; check(cudaMalloc(&best, 8 * stride), "malloc best"); check(cudaMemcpy(best, init.data(), 8 * stride, cudaMemcpyHostToDevice), "init best");
      if (j < K) {
        const DV &L = lev[j];
        long a = thrust::lower_bound(thrust::device, L.begin(), L.end(), lo) - L.begin();
        long b = thrust::lower_bound(thrust::device, L.begin(), L.end(), hi) - L.begin();
        if (b > a) { DV dummy; query(thrust::raw_pointer_cast(L.data()) + a, b - a, q, dummy, best, stride); }
      } else {
        for (int i = 1; i <= j / 2; i++) {
          run_pairs(lev[i], lev[j - i], i == j - i, true, lo, hi, [&](thrust::device_ptr<double> d, long n) { DV dummy; query(thrust::raw_pointer_cast(d), n, q, dummy, best, stride); });
        }
      }
      check(cudaDeviceSynchronize(), "sync");
      std::vector<u64> h(stride); check(cudaMemcpy(h.data(), best, 8 * stride, cudaMemcpyDeviceToHost), "copy best");
      for (int i = 0; i < stride; i++) { double v; memcpy(&v, &h[i], 8); out[((size_t)t * K + (j - 1)) * stride + i] = v; }
      cudaFree(best);
    }
    if (t % 5 == 0) fprintf(stderr, "target %d/%d done\n", t + 1, nT);
  }
  FILE *o = fopen(argv[2], "wb"); fwrite(out.data(), 8, out.size(), o); fclose(o);
  return 0;
}
