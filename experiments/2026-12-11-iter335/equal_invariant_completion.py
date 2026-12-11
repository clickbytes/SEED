"""Fit the charged sector at held-out same-sign kinematic crossings."""
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LEGACY = runpy.run_path(str(ROOT / "2026-12-11-iter289" / "charged_curve.py"))
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter310" / "signed_majorana.py"))
SOLVE = LEGACY["solve"]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def same_positive_projector(kin, alignment, orientation):
    r, delta = kin["r"], kin["delta_deg"]
    angles = np.array([kin["solar_sin2"], kin["atmospheric_sin2"], kin["reactor_sin2"]])
    s12,s23,s13 = np.sqrt(angles)
    c12,c23,c13 = np.sqrt(1-angles)
    p = np.exp(1j*np.deg2rad(delta)*orientation)
    v = np.array([[c12*c13,s12*c13,s13*p.conjugate()],
                  [-s12*c23-c12*s23*s13*p,c12*c23-s12*s23*s13*p,s23*c13],
                  [s12*s23-c12*c23*s13*p,-c12*s23-s12*c23*s13*p,c23*c13]])
    S = r*5/6+(1-r)*abs(v[2,2])**2
    c,k = 1+r-S, 5*r/36
    l3 = 4/(c+np.sqrt(c*c-8*k)) if alignment == 0 else 2/S
    eps = l3*np.sqrt(r)/6
    alpha = orientation*np.arccos(((1+r)*l3-4-25*eps*eps)/(8*eps))
    a = np.array([0,1,-1])
    b = np.array([1,2,0] if alignment else [1,0,2])
    u, _, _ = LEGACY["audit"]["takagi_by_hermitian_eigensystem"](np.outer(a,a)+eps*np.exp(1j*alpha)*np.outer(b,b))
    phases = u[2]/v[2]
    np.testing.assert_allclose(abs(phases),1,atol=1e-10)
    w = u@(v*phases[None,:]).conj().T
    np.testing.assert_allclose(w[2],[0,0,1],atol=1e-10)
    f = w[:2,0]
    return np.outer(f,f.conj()), alpha%(2*np.pi)


def main():
    cases = read(331, "output-phase-bands.json")
    tables = read(258, "nufit61_provenance.json")["normal_ordering_table"]
    hitlist = []
    for band in cases:
        for item in band["independent_scalar_window_crossings"]:
            coords = dict(T12=item["solar_sin2"], T13=item["reactor_sin2"], T23=item["atmospheric_sin2"],
                          DCP=item["phase"], DMA=item["scale_eV2"]*1000)
            if item["signs"] == [1,1] and all(all(release["intervals_3sigma"][key][0] <= val <=
                 release["intervals_3sigma"][key][1] for key,val in coords.items()) for release in tables.values()):
                hitlist.append(item)
    ordered = sorted(hitlist, key=lambda x: tuple(x[k] for k in ("phase","ratio","reactor_sin2","atmospheric_sin2")))
    selected = [ordered[0], ordered[len(ordered)//2], ordered[-1]]
    assert len({(x["phase"],x["ratio"],x["reactor_sin2"]) for x in selected}) == 3
    warm = next(row["crossings"][0]["trials"] for row in read(305,"output-reactor.txt")
                if abs(row["reactor_sin2"]-.02157) < 1e-12)
    starts = LEGACY["starts120"] + LEGACY["starts102"]
    out = []
    for item in selected:
        kin = {"r": item["ratio"], "delta_deg": item["phase"], "solar_sin2": item["solar_sin2"],
               "reactor_sin2": item["reactor_sin2"], "atmospheric_sin2": item["atmospheric_sin2"],
               "atmospheric_eV2": item["scale_eV2"], "solar_eV2": item["ratio"]*item["scale_eV2"]}
        # Explicitly override the imported solver's globals, isolated from the
        # archived script. The default 289 alignment-specific alpha is not used.
        SOLVE.__globals__.update(atm=kin["atmospheric_sin2"], reactor=kin["reactor_sin2"],
                                desired=same_positive_projector)
        fits = []
        for start,row in zip(starts,warm,strict=True):
            anchor = row["unit"] if all(row[k] == start[k] for k in ("alignment","operator","signs","orientation")) else None
            fit = SOLVE(kin,start,anchor)
            p = np.array(fit["physical"])
            left = LEGACY["INV"]["up_rotation"](fit["signs"])
            forward = LEGACY["audit"]["forward_gate_and_determinant"](
                p, left, int(fit["alignment"] == 120),fit["operator"],fit["signs"])
            fit["gate_decomposition"] = {"shared": forward["shared_gate"],
                                         "quark_held_out": forward["held_out_quark_residuals"],
                                         "half_heavy_mixing": fit["heavy"]/2}
            if fit["verified"]:
                fit["independent_signed_CP"] = CHECK["compute"](fit, kin["delta_deg"],kin["atmospheric_eV2"])
                idx = int(fit["alignment"] == 120)
                assert abs(fit["independent_signed_CP"]["aligned_signed_invariant"]-item["signed_invariants"][idx]) < 1e-9
            fits.append(fit)
        best = {str(a): min((f for f in fits if f["alignment"] == a), key=lambda f:(not f["verified"],f["loss"]))
                for a in (102,120)}
        out.append({"target": kin, "reference_signed_invariants": item["signed_invariants"], "best": best,
                    "pair": all(f["verified"] for f in best.values()), "trials": fits})
    path = HERE / "output-charged-equal.json"
    path.write_text(json.dumps({"eligible_331_hits": len(hitlist), "selected_cases": out}, indent=2)+"\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
