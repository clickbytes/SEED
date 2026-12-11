import json
from pathlib import Path
import runpy

from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
prior = p["c"]["SHARED"]["FIT"]["PRIOR"]
centre,width = prior["TARGET"][2], 2*prior["WIDTH"][2]
rows = []
r = .0000750/.002514
for phase in globals().get("phase_nodes", (253.5,254.,254.5,255.,255.5,256.)):
    p["set_phase"](phase)

    def residual(reactor):
        p["set_reactor"](reactor)
        return p["at_ratio"](r)[0]-3

    try:
        reactor = brentq(residual,.0185,.0255,xtol=1e-14)
    except ValueError as exc:
        rows.append(dict(phase=phase, bracket_error=str(exc)))
        continue
    row = p["verify"](reactor,r)
    row["reactor_gate_only"] = float(abs(reactor-centre)/width)
    rows.append(row)
print(json.dumps(rows,indent=2))
