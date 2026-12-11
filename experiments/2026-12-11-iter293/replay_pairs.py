"""Reconstruct all exact common-input witnesses and their marginal checks."""
import json
import math
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(root / "2026-12-11-iter204/independent_audit.py"))


def read(i, name):
    return json.loads((root / f"2026-12-11-iter{i}" / name).read_text(encoding="utf-8-sig"))


def inside(x, bound, circular=False):
    return any(bound[0]<=x+offset<=bound[1] for offset in ((-360,0,360) if circular else (0,)))


table = read(258,"nufit61_provenance.json")["normal_ordering_table"]
report = []
for row in read(289,"output-charged-curve.txt")["rows"]:
    if not row["pair"]:
        continue
    counts = {102:0,120:0}
    checks = []
    scale = row["atmospheric_eV2"]
    for candidate in row["trials"]:
        if not candidate["verified"]:
            continue
        alignment = candidate["alignment"]
        counts[alignment] += 1
        left = A["INV"]["up_rotation"](candidate["signs"])
        op = candidate["operator"]
        p = np.array([candidate["physical"]])
        gate = A["forward_gate_and_determinant"](p[0],left,int(alignment==120),op,candidate["signs"])
        lep = A["observe"](p,left,int(alignment==120),op)
        scaled_mass = lep["mee_meV"]*math.sqrt(scale/.002514)
        assert gate["independent_gate"]<=1 and p[0,2]<=2 and abs(p[0,5]-row["r"])<1e-12
        np.testing.assert_allclose(gate["mixing_angles"],[row["solar_sin2"],.447,.02270457184752106],
                                   atol=1e-9,rtol=0)
        assert abs(lep["delta_from_j_and_moduli_deg"]-row["delta_deg"])<1e-8 and abs(scaled_mass-3)<1e-9
        obs = dict(zip(("T12","T23","T13"),gate["mixing_angles"],strict=True))
        obs.update(DCP=lep["delta_from_j_and_moduli_deg"],DMA=scale*1000)
        checks.append({"alignment":alignment,"gate":gate["independent_gate"],"mass_meV":scaled_mass,
                       "marginals":{key: all(inside(x, item["intervals_3sigma"][q],q=="DCP")
                                              for q,x in obs.items()) for key,item in table.items()},
                       "JUNO_one_error":bool(abs(row["solar_eV2"]-7.5e-5)<=1.2e-6)})
    assert min(counts.values())>0
    report.append({"r":row["r"],"counts":counts,"checks":checks})
print(json.dumps(report,indent=2))
