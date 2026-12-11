"""Invert the desired charged Gram matrix and evaluate its quark sector."""
import contextlib
from itertools import product
import io
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import minimize

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    source = runpy.run_path(str(root / "2026-12-11-iter282/inverse_projector.py"))
C, INV, audit = (source[key] for key in ("C", "INV", "A"))
shared = INV["SHARED"]
adj = lambda x: x.conj().swapaxes(-1,-2)


def spectral(a, power):
    s,u = np.linalg.eigh(a)
    if np.any(s <= 0):
        raise ValueError("nonpositive Gram eigenvalue")
    return (u*s[:,None,:]**power) @ adj(u)


low = np.array([.13,.13,10.25,C["LOW"][2]])
high = np.array([.42,.42,10.91,C["HIGH"][2]])


def recover(units, op, P, alpha, r):
    y,z,Q,rd = (low+(high-low)*units).T
    cx,cy,cz = op
    bare = np.column_stack((0*y,cy*y,cz*z,0*y+cx)).reshape(-1,2,2)
    H0 = bare @ adj(bare)
    H = np.eye(2)[None,:,:]-P + (rd/Q)[:,None,None]**2*P
    B = spectral(H0,.5)
    inv = spectral(H0,-.5)
    X = B @ H @ B
    root_det = np.abs(cy*y*cz*z)*rd/Q
    Xroot = (X+root_det[:,None,None]*np.eye(2))/np.sqrt(
        np.trace(X,axis1=-2,axis2=-1).real+2*root_det)[:,None,None]
    F = (inv @ Xroot @ inv).swapaxes(-1,-2)
    vals, vec = np.linalg.eigh(F)
    mix = np.sqrt(np.maximum(0,(vals[:,1]/vals[:,0])**2-1))
    ray = vec[:,:,0]
    beta = np.arctan2(abs(ray[:,1]),abs(ray[:,0]))
    phi = np.angle(ray[:,0]*ray[:,1].conj())%(2*np.pi)
    return np.column_stack((y,z,mix,beta,phi,0*y+r,0*y+alpha))


def evaluate(units, op, a, left, orientation, P, alpha):
    model = recover(units,op,P,alpha,source["r"])
    _,down,charged,_ = shared["blocks"](model,op)
    ud = np.tile(np.eye(3,dtype=complex),(len(units),1,1))
    ud[:,:2,:2] = np.linalg.svd(down)[0][:,:,::-1]
    v = left.conj().T @ ud
    j = (v[:,0,0]*v[:,1,1]*v[:,0,1].conj()*v[:,1,0].conj()).imag
    u,s,_ = np.linalg.svd(charged)
    we = u[:,:,1]
    assert np.max(abs(we[:,:,None]*we.conj()[:,None,:]-P)) < 1e-8
    np.testing.assert_allclose(s[:,0]/s[:,1], (low[2]+(high[2]-low[2])*units[:,2]) /
                              (low[3]+(high[3]-low[3])*units[:,3]), atol=0,rtol=1e-7)
    obs = shared["evaluate"](model,a,left,op)
    gate = INV["CHECK"]["joint"](obs)
    loss = np.maximum(gate,model[:,2]/2) + 10*(orientation*j <= 0)
    return loss, gate, model, j


def main():
    points = np.random.default_rng(28601).random((4096,4))
    rows = []
    for a, op, signs, orientation in product((0,1), [(3,.5,1.5),(6,2/3,4.5),(3,4.5,1/6)],
                                             product((1,-1),repeat=2), (1,-1)):
        left = INV["up_rotation"](signs)
        P, alpha = source["target"](a,orientation)
        args = op,a,left,orientation,P,alpha
        losses,_,_,_ = evaluate(points,*args)
        best = points[int(np.argmin(losses))]
        result = minimize(lambda x: evaluate(x[None,:],*args)[0][0],best,method="Powell",
                          bounds=[(0,1)]*4,options={"maxiter":120,"xtol":1e-8})
        x = result.x if result.fun < float(losses.min()) else best
        loss, gate, model, j = evaluate(x[None,:],*args)
        row = {"alignment": 120 if a else 102,"operator":op,"signs":signs,
               "orientation":orientation,"loss":float(loss[0]),"gate":float(gate[0]),
               "physical":model[0].tolist(),"unit":x.tolist(),
               "hit":bool(gate[0]<=1 and model[0,2]<=2 and j[0]*orientation>0)}
        if row["hit"]:
            obs = audit["observe"](model,left,a,op)
            independent = audit["forward_gate_and_determinant"](model[0],left,a,op,signs)
            assert abs(independent["independent_gate"]-gate[0])<1e-8
            assert abs(obs["mee_meV"]-3)<1e-8 and abs(obs["delta_from_j_and_moduli_deg"]-255.76433268967656)<1e-7
            row["audit"] = obs | independent
        rows.append(row)
    print(json.dumps(sorted(rows,key=lambda row: row["loss"]),indent=2))


if __name__ == "__main__":
    main()
