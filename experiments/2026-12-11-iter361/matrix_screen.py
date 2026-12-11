import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter310/signed_majorana.py"))
read = p["read"]
groups = {338:read(338,"output-interior.txt")["scan"],
          345:[row["cubic_gate"] for row in read(345,"output-budget.txt")],
          350:read(350,"output-edges.txt"),353:read(353,"output-atmospheric-edges.txt"),
          356:read(356,"output-crossed.txt")}
rows = []
for iteration,cases in groups.items():
    for row in cases:
        if not row.get("pair"):
            continue
        kin = row["target"]
        samples = [p["compute"](t,kin["delta_deg"],kin["atmospheric_eV2"],True)
                   for t in row["trials"] if t["verified"]]
        a = [s["moduli_meV"] for s in samples if s["alignment"]==102]
        b = [s["moduli_meV"] for s in samples if s["alignment"]==120]
        diff = {k:[x[k]-y[k] for x in a for y in b] for k in a[0]}
        rows.append(dict(iteration=iteration,target=kin,reactor_sin2=row["reactor_sin2"],
            count=len(samples),pair_count=len(a)*len(b),diff={k:[min(v),max(v)] for k,v in diff.items()}))
envelope = {k:[min(s["diff"][k][0] for s in rows),max(s["diff"][k][1] for s in rows)]
            for k in rows[0]["diff"]}
print(json.dumps(dict(rows=rows,contrasts_meV=envelope),indent=2))
