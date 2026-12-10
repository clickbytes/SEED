"""Reproduce the exact off-diagonal imaginary-entry quark texture."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter188" / "quark_phase.py"))
YUKAWA = np.array([7.04e-6,3.56e-3,0.967])
YUKAWA_WIDTH = np.array([0.15e-6,0.06e-3,0.004])
PHASE = np.array([1j,1,1])


def decode(moduli, yukawas, signs, return_texture=False):
    k,u,v = moduli.T
    eigen = (yukawas/yukawas[:,2,None])*np.array((*signs,1))
    w = np.column_stack((u,v,np.sqrt(1-u*u-v*v)))
    hw = eigen*w
    second = hw-np.sum(hw*w,axis=1)[:,None]*w
    second /= np.linalg.norm(second,axis=1)[:,None]
    first = np.cross(second,w)
    orient = np.sign(np.sum(first*eigen*second,axis=1))
    first *= orient[:,None]
    orthogonal = np.stack((first,second,w),axis=1)
    h = (orthogonal*eigen[:,None,:]) @ orthogonal.swapaxes(-1,-2)
    assert np.max(abs(h[:,0,2])) < 1e-10
    assert np.all((h[:,0,1]>0) & (h[:,1,2]>0))
    complex_y = PHASE.conj()[None,:,None]*h*PHASE.conj()[None,None,:]
    singular = np.linalg.svd(complex_y,compute_uv=False)
    np.testing.assert_allclose(singular,abs(eigen[:,::-1]),atol=1e-10,rtol=0)

    a,b = first[:,0]**2,second[:,0]**2
    sd2 = (k*k-b)/(a-b)
    if np.any((sd2<0) | (sd2>1)):
        raise ValueError("the down 1–2 rotation cannot reproduce Vus")
    sd,cd = np.sqrt(sd2),np.sqrt(1-sd2)
    zero,one = np.zeros_like(sd),np.ones_like(sd)
    down = np.stack((cd,sd,zero,-sd,cd,zero,zero,zero,one),axis=-1).reshape(-1,3,3)
    if return_texture:
        return complex_y*yukawas[:,2,None,None],sd
    vmat = (orthogonal.swapaxes(-1,-2)*PHASE) @ down
    j = (vmat[:,0,0]*vmat[:,1,1]*vmat[:,0,1].conj()*vmat[:,1,0].conj()).imag
    vmat = np.where((j<0)[:,None,None],vmat.conj(),vmat)
    ud,_,ub = vmat[:,0].T
    cd,_,cb = vmat[:,1].T
    td,ts,tb = vmat[:,2].T
    alpha = np.angle(-td*tb.conj()/(ud*ub.conj()),deg=True)
    beta = np.angle(-cd*cb.conj()/(td*tb.conj()),deg=True)
    gamma = np.angle(-ud*ub.conj()/(cd*cb.conj()),deg=True)
    errors = [np.max(abs(abs(vmat[:,(0,0,1),(1,2,2)])-moduli)),
              np.max(abs(vmat @ vmat.conj().swapaxes(-1,-2)-np.eye(3))),
              np.max(abs(alpha+beta+gamma-180))]
    assert max(errors) < 1e-10
    return np.column_stack((alpha,gamma,abs(td/ts),abs(first[:,2]))),float(max(errors))


if __name__ == "__main__":
    rng = np.random.default_rng(19001)
    direct = PRIOR["CENTRE"]+rng.normal(size=(100000,3))*PRIOR["WIDTH"]
    masses = YUKAWA+rng.normal(size=(100000,3))*YUKAWA_WIDTH
    reference = PRIOR["decode"](PRIOR["CENTRE"][None,:])[0][0,2]
    rows = []
    for sign in product((1,-1),repeat=2):
        nominal,_ = decode(PRIOR["CENTRE"][None,:],YUKAWA[None,:],sign)
        values,error = decode(direct,masses,sign)
        rows.append({"signs":sign,"central":nominal[0].tolist(),
                     "alpha_shift_from_188":float(nominal[0,0]-reference),
                     "quantiles":np.quantile(values,[0.025,0.975],axis=0).tolist(),
                     "max_reconstruction_error":error})
    print(json.dumps({"coordinates":["alpha","gamma","R","abs_O13"],"rows":rows},indent=2))
