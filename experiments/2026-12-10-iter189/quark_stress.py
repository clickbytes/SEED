"""Reproduce the exact-modulus CKM stress calculation."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter188" / "quark_phase.py"))
CENTRE,WIDTH = PRIOR["CENTRE"],PRIOR["WIDTH"]


def matrix(angles, relative, z):
    su,sw,sd = np.sin(angles).T
    cu,cw,cd = np.cos(angles).T
    p = np.exp(1j*relative)
    row1 = np.column_stack((p*cu*cd+su*cw*sd,p*cu*sd-su*cw*cd,-su*sw))
    row2 = np.column_stack((p*su*cd-cu*cw*sd,p*su*sd+cu*cw*cd,cu*sw))
    row3 = np.column_stack((sw*sd,-sw*cd,cw))
    diag = np.sqrt(1-abs(z)**2)[:,None]
    return np.stack((diag*row1+z[:,None]*row3,row2,diag*row3-z.conj()[:,None]*row1),axis=1)


def moduli(v):
    return abs(v[:,(0,0,1),(1,2,2)])


def fit(inputs, relative, z):
    k,u,v = inputs.T
    sw = np.hypot(u,v)
    su,cu = u/sw,v/sw
    sd2 = (k*k-su*su*(1-sw*sw))/(cu*cu-su*su*(1-sw*sw))
    angles = np.column_stack((np.arcsin(su),np.arcsin(sw),np.arcsin(np.sqrt(sd2))))
    steps = 1e-6*np.eye(3)
    for _ in range(7):
        error = moduli(matrix(angles,relative,z))-inputs
        jacobian = np.stack([(moduli(matrix(angles+h,relative,z))
                              -moduli(matrix(angles-h,relative,z)))/2e-6
                             for h in steps],axis=-1)
        angles -= np.linalg.solve(jacobian,error[...,None])[...,0]
    ckm = matrix(angles,relative,z)
    j = (ckm[:,0,0]*ckm[:,1,1]*ckm[:,0,1].conj()*ckm[:,1,0].conj()).imag
    ckm = np.where((j<0)[:,None,None],ckm.conj(),ckm)
    ud,_,ub = ckm[:,0].T
    cd,_,cb = ckm[:,1].T
    td,_,tb = ckm[:,2].T
    alpha = np.angle(-td*tb.conj()/(ud*ub.conj()),deg=True)
    beta = np.angle(-cd*cb.conj()/(td*tb.conj()),deg=True)
    gamma = np.angle(-ud*ub.conj()/(cd*cb.conj()),deg=True)
    residuals = [np.max(abs(moduli(ckm)-inputs)),
                 np.max(abs(ckm@ckm.conj().swapaxes(-1,-2)-np.eye(3))),
                 np.max(abs(alpha+beta+gamma-180))]
    assert max(residuals)<1e-10
    assert np.all(j != 0) and np.all((gamma>0) & (gamma<180))
    return alpha,float(max(residuals))


def scan(phase_width,radius,rng):
    corners = [CENTRE+3*WIDTH*np.array(s) for s in product((-1,1),repeat=3)]+[CENTRE]
    disk = np.r_[0,radius*np.exp(2j*np.pi*np.arange(32)/32)]
    boundary = [(x,phase,z) for x in corners for phase in (-phase_width,0,phase_width) for z in disk]
    fixed_inputs,fixed_phase,fixed_z = zip(*boundary)
    inputs = np.vstack((CENTRE+3*WIDTH*rng.uniform(-1,1,(4096,3)),fixed_inputs))
    relative = np.radians(90+np.r_[rng.uniform(-phase_width,phase_width,4096),fixed_phase])
    z = np.r_[radius*np.sqrt(rng.random(4096))*np.exp(2j*np.pi*rng.random(4096)),fixed_z]
    output,error = fit(inputs,relative,z)
    return {"phase_width": phase_width,"rotation_radius":radius,"points":len(output),
            "alpha_range":[float(output.min()),float(output.max())],"max_error":error}


def at_relative(degrees):
    return float(fit(CENTRE[None,:],np.radians([degrees]),np.zeros(1))[0][0])


if __name__ == "__main__":
    baseline = at_relative(90)
    np.testing.assert_allclose(baseline,PRIOR["decode"](CENTRE[None,:])[0][0,2],atol=1e-10)
    rng = np.random.default_rng(18901)
    rows = [scan(p,r,rng) for p,r in ((1,0),(0,1e-5),(3,1e-4))]
    lo,hi = 70.,110.
    low,high = at_relative(lo),at_relative(hi)
    found = None
    if min(low,high)<=84.1<=max(low,high):
        for _ in range(45):
            mid = (lo+hi)/2
            if (at_relative(mid) < 84.1) == (low < high):
                lo = mid
            else:
                hi = mid
        found = (lo+hi)/2
        assert abs(at_relative(found)-84.1)<1e-8
    print(json.dumps({"baseline":baseline,"scans":rows,"relative_phase_at_direct_centre":found},indent=2))
