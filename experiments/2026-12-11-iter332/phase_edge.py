import json
from pathlib import Path
import runpy

from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prior = p["c"]["SHARED"]["FIT"]["PRIOR"]
centre,width = prior["TARGET"][2], 2*prior["WIDTH"][2]
edge = centre-width
r = .0000750/.002514
rows = []
for offset in (-.00005,-.00001,0.,.00001,.00005):
    reactor = float(edge+offset)
    p["set_reactor"](reactor)

    def residual(phase):
        p["set_phase"](phase)
        return p["at_ratio"](r)[0]-3

    phase = brentq(residual,256.,256.25,xtol=1e-14)
    p["set_phase"](phase)
    row = p["verify"](reactor,r)
    row["reactor_gate_only"] = float(abs(reactor-centre)/width)
    rows.append(row)
print(json.dumps(rows,indent=2))
