import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
p=root/"2026-12-11-iter413/tangent_contact.py"
rows={}
for target in (2.95,2.99,3.,3.01,3.05):
    with contextlib.redirect_stdout(StringIO()):
        rows[target]=runpy.run_path(str(p),init_globals=dict(ee_target=target))["rows"]
result=[]
for i,anchor in enumerate((255.,257.5)):
    values={f"{t:.2f}":r[i]["controls"][-1] for t,r in rows.items()}
    a,b,c,d,e=values.values()
    result.append(dict(phase=anchor,targets=values,
                      angle_sensitivity_small_deg_per_meV=(d["cap_deg"]-b["cap_deg"])/.02,
                      angle_sensitivity_large_deg_per_meV=(e["cap_deg"]-a["cap_deg"])/.10))
print(json.dumps(result,indent=2))
