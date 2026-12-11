"""Verify the mass symmetry under simultaneous intrinsic and Dirac conjugation."""
import contextlib
from itertools import product
import io
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(root / "2026-12-11-iter266/tau_102.py"))
audit = engine["audit"]
s12, s23, s13 = np.sqrt([.31332764764391396, .447, .02270457184752106])
c12, c23 = np.sqrt(1-np.array([s12*s12, s23*s23]))
m3 = np.sqrt(.002514)*1000


def reconstruct(r, alignment, epsilon, alpha, delta):
    a = np.array([0, 1, -1])
    b = np.array([1, 0, 2]) if alignment == 0 else np.array([1, 2, 0])
    matrix = np.outer(a, a) + epsilon * np.exp(1j*alpha) * np.outer(b, b)
    U, _, _ = audit["takagi_by_hermitian_eigensystem"](matrix)
    cp = np.exp(1j*delta)
    z = (s12/s13*cp*U[2,1]/U[2,2]*c23/(-c12*s23-s12*c23*s13*cp))**2
    phase = z/abs(z)
    return abs(m3*np.sqrt(r)*s12*s12*(1-s13*s13)*phase+m3*s13*s13), phase


rows = []
for r, alignment, sign in product((.029, .0293, .0299, .0308), (0, 1), (-1, 1)):
    source = engine["simple_check"](r, alignment, sign)
    alpha = np.deg2rad(source["alpha_deg"])
    delta = np.deg2rad(105.0)
    normal, phase = reconstruct(r, alignment, source["epsilon"], alpha, delta)
    mirrored, phase_mirrored = reconstruct(r, alignment, source["epsilon"], -alpha, -delta)
    assert abs(normal-source["mass_meV"]) < 1e-12
    assert abs(normal-mirrored) < 1e-12 and abs(phase.conjugate()-phase_mirrored) < 1e-12
    rows.append({"r": r, "alignment": 102 if alignment == 0 else 120, "intrinsic_sign": sign,
                 "mass_meV": normal, "conjugate_mass_meV": mirrored,
                 "phase_conjugation_error": abs(phase.conjugate()-phase_mirrored)})
print(json.dumps(rows, indent=2))
