import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.interpolate import PchipInterpolator

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    s = runpy.run_path(str(root / "2026-12-11-iter341/branch_shape.py"))
x,y = s["x"][s["train"]],s["y"][s["train"]]
cubic = PchipInterpolator(x,y,axis=0)
forward = s["forward"]
rows = []
for phase in (256.38,256.66,256.93,257.22,257.62,257.94,258.29,258.71):
    models = {"nearest":y[np.argmin(abs(phase-x))].copy(),
              "linear":np.array([np.interp(phase,x,u) for u in y.T]),
              "pchip":cubic(phase)}
    row = dict(phase=phase,methods={})
    for label,dials in models.items():
        history = []
        for i in range(3):
            res = forward(phase,dials)-3
            history.append(float(np.max(abs(res))))
            if i==2:
                break
            basis = np.eye(2)*1e-6
            jac = np.column_stack([(forward(phase,dials+h)-forward(phase,dials-h))/(2e-6)
                                   for h in basis])
            dials = dials-np.linalg.solve(jac,res)
        row["methods"][label] = dict(errors=history,angles=dials.tolist(),
            first_hit=next((i for i,e in enumerate(history) if e<1e-9),None))
        if label=="pchip" and history[-1]<1e-10:
            row["cubic_gate"] = s["p"]["verify"](dials[0],s["r"],dials[1])
    rows.append(row)
print(json.dumps(rows,indent=2))
