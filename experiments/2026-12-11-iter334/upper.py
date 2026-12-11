import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import least_squares

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prev = p["c"]["read"](325,"output-extended.txt")
seed_phase = globals().get("seed_phase",257.5)
seed = next(row for row in prev if row.get("target",{}).get("delta_deg")==seed_phase)
last = [seed["reactor_sin2"],seed["atmospheric_sin2"]]
r = .000075/.002514
rows = []
for phase in globals().get("phase_nodes",(258.,259.,260.,261.)):
    p["set_phase"](phase)

    def residual(x):
        reactor,atm = x
        p["set_reactor"](reactor)
        return np.array(p["p"]["evaluate"](r,atm))-3

    opt = least_squares(residual,last,bounds=([.02,.438],[.028,.465]),
                        ftol=1e-13,gtol=1e-13,xtol=1e-13)
    if max(abs(opt.fun)) < 1e-10:
        last = opt.x
        row = p["verify"](*[last[0],r,last[1]])
    else:
        row = {"phase":phase,"residual":opt.fun.tolist(),"point":opt.x.tolist()}
    rows.append(row)
print(json.dumps(rows,indent=2))
