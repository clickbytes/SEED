import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import least_squares

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prior = p["c"]["SHARED"]["FIT"]["PRIOR"]
centre,width = prior["TARGET"][2], 2*prior["WIDTH"][2]
seed = next(row for row in p["c"]["read"](334,"output-upper.txt")
            if row.get("target",{}).get("delta_deg")==259)
start = [259.1,seed["atmospheric_sin2"]]
r = .000075/.002514
rows = []
for offset in (-.00005,-.00001,0.,.00001,.00005):
    reactor = float(centre+width+offset)
    p["set_reactor"](reactor)

    def residual(x):
        phase,atm = x
        p["set_phase"](phase)
        return np.array(p["p"]["evaluate"](r,atm))-3

    opt = least_squares(residual,start,bounds=([259.,.438],[260.,.465]),
                        ftol=1e-13,gtol=1e-13,xtol=1e-13)
    assert max(abs(opt.fun)) < 1e-10
    phase,atm = opt.x
    p["set_phase"](phase)
    row = p["verify"](reactor,r,atm)
    row["reactor_gate_only"] = float(abs(reactor-centre)/width)
    rows.append(row)
print(json.dumps(rows,indent=2))
