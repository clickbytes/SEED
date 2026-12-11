import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
p = runpy.run_path(str(root / "2026-12-11-iter310/signed_majorana.py"))
rows = []
for i, filename in [(313,"output-fixed-mass.txt"),(317,"output-splittings.txt"),
                    (325,"output-extended.txt")]:
    for r in p["read"](i,filename):
        if not r.get("pair"):
            continue
        kin = r["target"]
        samples = [p["compute"](t,kin["delta_deg"],kin["atmospheric_eV2"])
                   for t in r["trials"] if t["verified"]]
        assert {t["alignment"] for t in samples} == {102,120}
        summary = {a: {name:[min(q[name] for q in samples if q["alignment"]==a),
                             max(q[name] for q in samples if q["alignment"]==a)]
                       for name in ("aligned_signed_invariant","emu_meV")}
                   for a in (102,120)}
        rows.append(dict(iteration=i,target=kin,reactor_sin2=r["reactor_sin2"],summary=summary,
                         samples=samples))
print(json.dumps(rows,indent=2))
