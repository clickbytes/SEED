import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    arc=runpy.run_path(str(root/"2026-12-11-iter361/matrix_screen.py"))
    cover=runpy.run_path(str(root/"2026-12-11-iter425/rank_two_bound.py"),
                         init_globals=dict(mean_square=True,tau_channel=True))
err=[]
for group in arc["groups"].values():
    for row in group:
        if not row.get("pair"):
            continue
        k=row["target"]
        pred=[]
        for t in row["trials"]:
            if t["verified"]:
                v=arc["p"]["compute"](t,k["delta_deg"],k["atmospheric_eV2"],True)["moduli_meV"]
                pred.append((t["alignment"],v["emu"]**2+v["etau"]**2))
        err.extend(abs(a-b) for i,a in pred for j,b in pred if i==102 and j==120)
assert max(err)<1e-8
print(json.dumps(dict(worst=cover["worst"],comparisons=len(err),max_squared_sum_error_meV2=max(err)),indent=2))
