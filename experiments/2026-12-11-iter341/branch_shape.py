import json
from pathlib import Path
import runpy

import numpy as np
from scipy.interpolate import PchipInterpolator

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
rows = p["c"]["read"](338,"output-interior.txt")["scan"]
assert all(x["pair"] for x in rows)
x = np.array([s["target"]["delta_deg"] for s in rows])
y = np.array([[s["reactor_sin2"],s["atmospheric_sin2"]] for s in rows])
r = .000075/.002514


def forward(phase, dials):
    p["set_phase"](phase)
    p["set_reactor"](dials[0])
    return np.array(p["p"]["evaluate"](r,dials[1]))


train, test = np.arange(0,11,2), np.arange(1,11,2)
models = {"endpoint": y[0]+(x[test,None]-x[0])/(x[-1]-x[0])*(y[-1]-y[0]),
          "linear": np.column_stack([np.interp(x[test],x[train],q[train]) for q in y.T]),
          "pchip": PchipInterpolator(x[train],y[train],axis=0)(x[test])}
errors = {}
for label, estimate in models.items():
    residual = np.array([forward(phase, dials)-3 for phase,dials in zip(x[test],estimate)])
    errors[label] = {"max_coordinate": np.max(abs(estimate-y[test]),axis=0).tolist(),
                     "max_mass_meV": float(np.max(abs(residual))),
                     "per_test_masses_minus_three_meV": residual.tolist()}
slopes, determinants = [], []
for fac in (1.,.5):
    ss, dd = [], []
    for phase, dials in zip(x,y):
        steps = np.eye(2)*fac*1e-5
        jac = np.column_stack([(forward(phase,dials+h)-forward(phase,dials-h))/(2*max(h))
                               for h in steps])
        delta = fac*.001
        pcol = (forward(phase+delta,dials)-forward(phase-delta,dials))/(2*delta)
        ss.append(np.linalg.solve(jac,-pcol).tolist())
        dd.append(float(np.linalg.det(jac)))
    slopes.append(ss)
    determinants.append(dd)
print(json.dumps(dict(test_phases=x[test].tolist(),models=errors,
                      slopes=slopes,determinants=determinants),indent=2))
