import json
from pathlib import Path
import runpy

from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prior = p["c"]["SHARED"]["FIT"]["PRIOR"]
centre,width = prior["TARGET"][2], 2*prior["WIDTH"][2]
rows = []
for solar in (.0000744,.0000745,.0000750):
    r = solar/.002514

    def residual(reactor):
        p["set_reactor"](reactor)
        return p["at_ratio"](r)[0]-3

    reactor = brentq(residual,.019,.024,xtol=1e-14)
    row = p["verify"](reactor,r)
    row["reactor_gate_only"] = float(abs(reactor-centre)/width)
    rows.append(row)
print(json.dumps(rows,indent=2))
