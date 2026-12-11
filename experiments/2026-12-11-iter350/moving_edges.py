import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import least_squares

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prior = p["c"]["SHARED"]["FIT"]["PRIOR"]
centre,width = prior["TARGET"][2], 2*prior["WIDTH"][2]
rows = []
for side,iteration,name in [(-1,332,"output-phase-edge.txt"),(1,337,"output-edge.txt")]:
    archive = p["c"]["read"](iteration,name)[2]
    start = [archive["target"]["delta_deg"],archive["atmospheric_sin2"]]
    for solar in (.0000748,.0000752):
        r = solar/.002514
        for inset in (0.,.00002):
            reactor = float(centre+side*(width-inset))
            p["set_reactor"](reactor)

            def residual(x):
                phase,atm = x
                p["set_phase"](phase)
                return np.array(p["p"]["evaluate"](r,atm))-3

            opt = least_squares(residual,start,bounds=([254.,.438],[262.,.470]),
                                ftol=1e-13,gtol=1e-13,xtol=1e-13)
            assert max(abs(opt.fun)) < 1e-10
            phase,atm = opt.x
            p["set_phase"](phase)
            row = p["verify"](reactor,r,atm)
            row.update(side=side,inset=inset,phase_shift=float(phase-start[0]))
            rows.append(row)
print(json.dumps(rows,indent=2))
