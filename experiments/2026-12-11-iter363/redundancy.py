import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    prior = runpy.run_path(str(root / "2026-12-11-iter361/matrix_screen.py"))
compute = prior["p"]["compute"]
rows = []
for it,group in prior["groups"].items():
    for row in group:
        if not row.get("pair"):
            continue
        k = row["target"]
        samples = [compute(t,k["delta_deg"],k["atmospheric_eV2"],True)
                   for t in row["trials"] if t["verified"]]
        a = [s for s in samples if s["alignment"]==102]
        b = [s for s in samples if s["alignment"]==120]
        for u in a:
            for v in b:
                w = np.array(u["row_ratios"])
                dif = float(np.max(abs(w-np.array(v["row_ratios"]))))
                assert dif < 1e-10
                z = w[:,0]+1j*w[:,1]
                names=("ee","emu","etau","mumu","mutau","tautau")
                diff = np.array([u["moduli_meV"][n]**2-v["moduli_meV"][n]**2 for n in names])
                direction = np.array([(z[i]*z[j]).imag for i,j in
                                      ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))])
                assert abs(direction[1])>1e-4
                reconstructed = diff[1]*direction/direction[1]
                error = float(np.max(abs(diff-reconstructed)))
                assert error < 1e-8
                rows.append(dict(iteration=it, phase=k["delta_deg"],error_meV2=error,
                    ratio_error=dif, direction_imag=direction.tolist()))
print(json.dumps(dict(comparisons=len(rows),max_error_meV2=max(r["error_meV2"] for r in rows),
                      max_ratio_error=max(r["ratio_error"] for r in rows),rows=rows),indent=2))
