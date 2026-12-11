"""Screen charged rotations against the required projector at the crossing."""
import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
C = runpy.run_path(str(ROOT / "2026-12-11-iter206/condition_q.py"))
A = runpy.run_path(str(ROOT / "2026-12-11-iter204/independent_audit.py"))
r, delta = .029579080085459987, np.deg2rad(255.76433268967656)
ss12, ss23, ss13 = .31532485169015323, .447, .02270457184752106
s12, s23, s13 = np.sqrt([ss12, ss23, ss13])
c12, c23, c13 = np.sqrt(1-np.array([ss12, ss23, ss13]))


def target(alignment, orientation):
    p = np.exp(1j*delta*orientation)
    V = np.array([[c12*c13,s12*c13,s13*p.conjugate()],
                  [-s12*c23-c12*s23*s13*p,c12*c23-s12*s23*s13*p,s23*c13],
                  [s12*s23-c12*c23*s13*p,-c12*s23-s12*c23*s13*p,c23*c13]])
    S = r*5/6+(1-r)*abs(V[2,2])**2
    c, k = 1+r-S, 5*r/36
    l3 = 4/(c+np.sqrt(c*c-8*k)) if alignment == 0 else 2/S
    eps = l3*np.sqrt(r)/6
    alpha = (-1 if alignment else 1)*orientation*np.arccos(((1+r)*l3-4-25*eps*eps)/(8*eps))
    a = np.array([0,1,-1])
    b = np.array([1,2,0]) if alignment else np.array([1,0,2])
    u, _, _ = A["takagi_by_hermitian_eigensystem"](np.outer(a,a)+eps*np.exp(1j*alpha)*np.outer(b,b))
    phases = u[2]/V[2]
    np.testing.assert_allclose(abs(phases), 1, atol=1e-10)
    rotation = u @ (V*phases[None,:]).conj().T
    np.testing.assert_allclose(rotation[2], [0,0,1], atol=1e-10)
    physical = (rotation.conj().T @ u)[0]
    m3 = np.sqrt(.002514)*1000
    assert abs(abs(m3*(np.sqrt(r)*physical[1]**2+physical[2]**2))-3) < 1e-9
    f = rotation[:2,0]
    return np.outer(f,f.conj()), alpha % (2*np.pi)


units = np.random.default_rng(28201).random((4096,7))
units[:,5] = (r-C["LOW"][5])/(C["HIGH"][5]-C["LOW"][5])
INV = C["INVERSE"]
rows = []
for alignment, op, signs in product((0,1), [(3,.5,1.5),(6,2/3,4.5),(3,4.5,1/6)],
                                    product((1,-1), repeat=2)):
    left = INV["up_rotation"](signs)
    group = {"alignment": "120" if alignment else "102", "mirror": 1, "operator": op}
    for orientation in (1,-1):
        desired, alpha = target(alignment, orientation)
        units[:,6] = alpha/(2*np.pi)
        _,gate,physical,_,valid = C["evaluate"](units,left,group,1,1,compute_holdout=False)
        _,down,charged,_ = INV["SHARED"]["blocks"](physical,op)
        ud = np.linalg.svd(down)[0][:,:,::-1]
        ud3 = np.tile(np.eye(3,dtype=complex),(len(ud),1,1))
        ud3[:,:2,:2] = ud
        v = left.conj().T @ ud3
        j = (v[:,0,0]*v[:,1,1]*v[:,0,1].conj()*v[:,1,0].conj()).imag
        keep = valid & (gate <= 1) & (np.sign(j) == orientation)
        if not keep.any():
            continue
        we = np.linalg.svd(charged[keep])[0][:,:,1]
        projectors = we[:,:,None]*we.conj()[:,None,:]
        distances = np.linalg.norm(projectors-desired,axis=(1,2))
        best = int(np.argmin(distances))
        rows.append({"alignment": group["alignment"], "operator": op, "signs": signs,
                     "orientation": orientation, "count": int(keep.sum()),
                     "projector_distance": float(distances[best]),
                     "physical": physical[keep][best].tolist()})
print(json.dumps(sorted(rows,key=lambda row: row["projector_distance"]),indent=2))
