"""N03 — If the Koide-like relation Q=2/3 also held for neutrino masses, what would it imply? (exploratory, NOT a test: no data to compare except cosmological bounds).
FROZEN SPEC: use NuFIT dm21^2=7.49e-5, dm31^2=2.513e-3 eV^2 (NO) and dm32^2 analog for IO (dm31^2=-2.484e-3 magnitude used as |dm32|... use dm_atm=2.484e-3).
Solve Q(m1,m2,m3)=2/3 for lightest mass m_l in [0,0.5] eV. Report all roots and Sum m_nu; compare with bounds 0.064 (DESI-LCDM), 0.12 (Planck+BAO), 0.16 (DESI-w0wa).
Interpretation rule: a root with Sum <= 0.12 eV is 'allowed'; NOT evidence for the relation (post hoc, no mechanism). Control: same scan for Q=1/2 and Q=3/4 show how often roots exist for arbitrary Q (to show 2/3 is not special for neutrinos).
"""
import numpy as np, json
from scipy.optimize import brentq
d21, d31no, datm_io = 7.49e-5, 2.513e-3, 2.484e-3
def masses(ml, order):
    if order == "NO": return np.array([ml, np.sqrt(ml**2+d21), np.sqrt(ml**2+d31no)])
    return np.array([np.sqrt(ml**2+datm_io-d21), np.sqrt(ml**2+datm_io), ml])
Q = lambda m: m.sum()/np.sqrt(m).sum()**2
out = {}
for target in (2/3, 0.5, 0.75):
    for order in ("NO", "IO"):
        g = np.linspace(1e-6, 0.5, 20001); f = np.array([Q(masses(x, order))-target for x in g])
        roots = [brentq(lambda x: Q(masses(x, order))-target, g[i], g[i+1]) for i in range(len(g)-1) if f[i]*f[i+1] < 0]
        out[f"Q={target:.3f}_{order}"] = [{"m_light_eV": r, "Sum_eV": float(masses(r, order).sum())} for r in roots]
        print(f"Q={target:.3f} {order}: Qrange [{f.min()+target:.3f},{f.max()+target:.3f}] roots", [(round(r, 5), round(float(masses(r, order).sum()), 4)) for r in roots])
json.dump(out, open("results/N03_koide_neutrino.json", "w"), indent=1)
