"""Replay physical model points against only the available marginal intervals."""
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(root / "2026-12-11-iter204/independent_audit.py"))


def read(i, name):
    return json.loads((root / f"2026-12-11-iter{i}" / name).read_text(encoding="utf-8-sig"))


def inside(x, bounds, circular=False):
    return any(bounds[0] <= x+y <= bounds[1] for y in ((-360,0,360) if circular else (0,)))


scale = .002514
table = read(258,"nufit61_provenance.json")["normal_ordering_table"]
rows = []
for alignment, entries in [(102, [w for w in read(283,"output-refined.txt") if w["verified_hit"]]),
                           (120, [w for w in read(284,"output-smooth-gate.txt")["trials"] if w["target_width_hit"]])]:
    for row in entries:
        op, signs = row["operator"], row["signs"]
        left = A["INV"]["up_rotation"](signs)
        p = np.array([row["physical"]])
        gate = A["forward_gate_and_determinant"](p[0],left,int(alignment == 120),op,signs)
        lep = A["observe"](p,left,int(alignment == 120),op)
        assert gate["independent_gate"]<=1 and p[0,2]<=2
        s12,s23,s13 = gate["mixing_angles"]
        obs = {"T12":s12,"T23":s23,"T13":s13,"DMA":scale*1000,"DCP":lep["delta_from_j_and_moduli_deg"]}
        comparisons = {k:{key:inside(value, item["intervals_3sigma"][key],key=="DCP")
                          for key,value in obs.items()} for k,item in table.items()}
        solar = scale*p[0,5]
        rows.append({"alignment":alignment,"gate":gate["independent_gate"],"operator":op,
                     "signs":signs,"mee_meV":lep["mee_meV"],"observables":obs,"NuFIT_marginals":comparisons,
                     "solar_eV2":float(solar),"JUNO_one_quoted_error":bool(abs(solar-7.50e-5)<=.12e-5)})
print(json.dumps(rows,indent=2))
