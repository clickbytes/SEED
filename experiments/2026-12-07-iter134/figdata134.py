"""Numbers for the iteration-134 infographic (docs/figures/lambda-criticality.png), from rge134.py (three-loop running,
Buttazzo et al. beta functions). Descriptive, made after the registered test; no new statistic.
Run: python figdata134.py figdata134.json   then   python figure134.py figdata134.json OUT.png en|pl
(the figure needs matplotlib, which is not a dependency of the package)."""
import json, math, sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import rge134 as r

MU0, MPL = 173.34, 1.22e19
A3 = 0.1180

def start(Mt, Mh, a3=A3):
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    return np.array(r.couplings(math.sqrt(5 / 3) * 0.35830, 0.64779, g3, yt, lam))

def to_planck(x0, steps=600):
    x = np.array(x0, float); t0, t1 = 2 * math.log(MU0), 2 * math.log(MPL); h = (t1 - t0) / steps
    for _ in range(steps):
        k1 = r.beta(x); k2 = r.beta(x + h/2*k1); k3 = r.beta(x + h/2*k2); k4 = r.beta(x + h*k3)
        x = x + h/6*(k1 + 2*k2 + 2*k3 + k4)
    return x

def profile(Mt, Mh, n=300):
    """lambda(mu), beta(mu), y_t(mu), g's along log10 mu."""
    x = start(Mt, Mh); mus = np.logspace(math.log10(MU0), math.log10(MPL), n); out = []
    prev = MU0
    for mu in mus:
        if mu > prev: x = r.run(x, prev, mu, 3, steps=6)
        prev = mu
        out.append([math.log10(mu), x[4], r.beta_lambda_dlnmu(x), math.sqrt(x[3]), math.sqrt(x[0]), math.sqrt(x[1]), math.sqrt(x[2])])
    return out

D = {}
D["obs"] = profile(172.57, 125.20)
D["crit_mt"] = profile(170.81, 125.20)
D["double"] = profile(174.26, 132.0)
xo = to_planck(start(172.57, 125.20))
D["planck_obs"] = {"g1": math.sqrt(xo[0]), "g2": math.sqrt(xo[1]), "g3": math.sqrt(xo[2]), "yt": math.sqrt(xo[3]), "lam": xo[4], "beta": r.beta_lambda_dlnmu(xo)}
# grid over (Mt, Mh)
Mt = np.linspace(160, 185, 126); Mh = np.linspace(110, 150, 101)
MT, MH = np.meshgrid(Mt, Mh)
X = np.stack([start(a, b) for a, b in zip(MT.ravel(), MH.ravel())], axis=1)
XP = to_planck(X)
D["grid"] = {"Mt": Mt.tolist(), "Mh": Mh.tolist(), "lam": XP[4].reshape(MH.shape).tolist(), "beta": (2 * r.beta(XP)[4]).reshape(MH.shape).tolist()}
# Mh needed at observed Mt
lo, hi = 120.0, 140.0
for _ in range(40):
    mid = (lo + hi) / 2
    if to_planck(start(172.57, mid))[4] > 0: hi = mid
    else: lo = mid
D["mh_needed"] = (lo + hi) / 2
json.dump(D, open(sys.argv[1], "w"))
print("planck", {k: round(v, 5) for k, v in D["planck_obs"].items()}, "Mh needed", round(D["mh_needed"], 2))
