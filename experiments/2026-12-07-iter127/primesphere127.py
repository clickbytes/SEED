import numpy as np, itertools, math
rng = np.random.default_rng(7)
R = 8
g = np.arange(-R, R + 1)
V = np.array(list(itertools.product(g, g, g, g)))
N = (V ** 2).sum(1)
gcd = np.gcd.reduce(np.abs(V), axis=1)
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
# Jacobi check: r4(p) = 8(p+1)
for p in [3, 5, 7, 11, 13, 29]:
    print("r4(%d) = %d, 8(p+1) = %d" % (p, (N == p).sum(), 8 * (p + 1)))
P = 29
prime_shells = [p for p in range(3, P + 1) if isprime(p)]
A = V[np.isin(N, prime_shells)]
nA = len(A)
print("prime shells", prime_shells, "points", nA)
# control 1: composite shells, primitive vectors only (distinct directions), same count
comp = [n for n in range(4, 200) if not isprime(n)]
B = []
for n in comp:
    m = (N == n) & (gcd == 1)
    B.append(V[m])
    if sum(len(b) for b in B) >= nA: break
B = np.vstack(B)[:nA]
print("composite control: shells up to", n, "points", len(B))
# control 2: random points on S3
C = rng.normal(size=(nA, 4)); C /= np.linalg.norm(C, axis=1)[:, None]
unit = lambda X: X / np.linalg.norm(X, axis=1)[:, None]
T = rng.normal(size=(20000, 4)); T /= np.linalg.norm(T, axis=1)[:, None]
for name, X in [("prime shells", unit(A.astype(float))), ("composite shells (primitive)", unit(B.astype(float))), ("random on S3", C)]:
    cs = (T @ X.T).max(1)
    ang = np.degrees(np.arccos(np.clip(cs, -1, 1)))
    print("%-30s mean nearest angle %.2f deg, 95th pct %.2f" % (name, ang.mean(), np.percentile(ang, 95)))
# the five directions used in iteration 127
for d in [(0,1,1,1),(1,0,0,0),(0,0,1,1),(0,1,0,0),(0,0,1,0)]:
    n = sum(x*x for x in d); print(d, "norm^2", n, "prime" if isprime(n) else "not prime")
# all nonzero 0/1 vectors
vs = [v for v in itertools.product([0,1], repeat=4) if any(v)]
print("0/1 vectors with prime norm^2:", sum(isprime(sum(x*x for x in v)) for v in vs), "of", len(vs))
# basis dependence: (mu, md) -> (md-mu, md+mu)
