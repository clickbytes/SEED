import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter313/fixed_mass.py"))
rows = p["c"]["read"](338,"output-interior.txt")["scan"]
r0 = .000075/.002514
rows_out = []
for phase in (256.55,257.05,258.05,258.55):
    row = next(q for q in rows if q["target"]["delta_deg"]==phase)
    orig = np.array([row["reactor_sin2"],row["atmospheric_sin2"]])
    p["set_phase"](phase)

    def forward(r,x):
        p["set_reactor"](x[0])
        return np.array(p["p"]["evaluate"](r,x[1]))-3

    def jac(r,x):
        return np.column_stack([(forward(r,x+h)-forward(r,x-h))/(2e-6) for h in np.eye(2)*1e-6])

    dr = 1e-6
    j = jac(r0,orig)
    tangent = np.linalg.solve(j,-(forward(r0+dr,orig)-forward(r0-dr,orig))/(2*dr))
    for solar in (.0000748,.0000752):
        r = solar/.002514
        out = dict(phase=phase,solar_eV2=solar,methods={})
        for name,x in (("archived",orig.copy()),("tangent",orig+(r-r0)*tangent)):
            history = []
            for i in range(3):
                f = forward(r,x)
                history.append(float(np.max(abs(f))))
                if i < 2:
                    x = x-np.linalg.solve(jac(r,x),f)
            out["methods"][name] = dict(errors=history,angles=x.tolist())
            if history[-1]<1e-10 and "full" not in out:
                out["full"] = p["verify"](x[0],r,x[1])
        rows_out.append(out)
print(json.dumps(rows_out,indent=2))
