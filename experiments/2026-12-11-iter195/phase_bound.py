"""Verify continuous exclusions around the real charged-lepton phases."""

import json
import math
import runpy
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-11-iter194" / "interval_cp.py"))
I = PRIOR["Interval"]
FIT = PRIOR["FIT"]


def complement(x):
    remaining = 1-x.square()
    return I(np.maximum(remaining.lo,0),remaining.hi).sqrt()


def probabilities(r,ca,s,sg,alignment,g_sign,a_sign):
    cg,sa = g_sign*complement(sg),a_sign*complement(ca)
    h = 6*(1+r)/r.sqrt()-8*ca
    eps = 8/(h+(h.square()-400).sqrt())
    heavy = (4+25*eps.square()+8*eps*ca)/(1+r)
    c = complement(s)
    multiplier = 0 if alignment==0 else 2
    dot_ab = -2 if alignment==0 else 2

    def row(xr,xi,yr,yi):
        p0 = ((2*xr-yr).square()+(2*xi-yi).square())/6
        br,bi = xr+multiplier*yr,xi+multiplier*yi
        real = yr*br+yi*bi
        imag = yr*bi-yi*br
        norm = 2*(yr.square()+yi.square())+5*eps.square()*(br.square()+bi.square())
        norm += 2*dot_ab*eps*(ca*real-sa*imag)
        p3 = (norm/heavy-r*(1-p0))/(1-r)
        return 1-p0-p3,p3

    e2,e3 = row(c,I(0),s*cg,-s*sg)
    _,mu3 = row(-s*cg,-s*sg,c,I(0))
    return e2,e3,mu3


def certificate(width,alignment,g_sign,a_sign):
    target,error = FIT["PRIOR"]["TARGET"][:3],FIT["PRIOR"]["WIDTH"][:3]
    lower,upper = target-2*error-1e-14,target+2*error+1e-14
    orig_lo = np.array([0.0290-1e-14,-1.,0.,0.])
    orig_hi = np.array([0.0308+1e-14,1.,0.10,math.sin(math.radians(width))+1e-14])
    lo,hi = orig_lo[None,:],orig_hi[None,:]
    visited = 0
    for level in range(21):
        visited += len(lo)
        e2,e3,mu3 = probabilities(*(I(lo[:,i],hi[:,i]) for i in range(4)),alignment,g_sign,a_sign)
        den = 1-e3
        tests = (e3-lower[2],upper[2]-e3,e2-lower[0]*den,upper[0]*den-e2,
                 mu3-lower[1]*den,upper[1]*den-mu3)
        possible = np.logical_and.reduce([item.hi>=0 for item in tests])
        lo,hi = lo[possible],hi[possible]
        if not len(lo) or level==20:
            break
        axis = np.argmax((hi-lo)/(orig_hi-orig_lo),axis=1)
        index = np.arange(len(lo))
        middle = (lo[index,axis]+hi[index,axis])/2
        h1,l2 = hi.copy(),lo.copy()
        h1[index,axis],l2[index,axis] = middle,middle
        lo,hi = np.vstack((lo,l2)),np.vstack((h1,hi))
    return {"width":width,"alignment":alignment,"cos_gamma_sign":g_sign,
            "sin_alpha_sign":a_sign,"visited":visited,"unresolved":len(lo)}


def control(alignment,g_sign,a_sign,rng):
    r,ca,s,sg = rng.uniform([0.029,-1,0,0],[0.0308,1,0.1,2**-0.5],size=(4096,4)).T
    bands = probabilities(I(r),I(ca),I(s),I(sg),alignment,g_sign,a_sign)
    a = np.array([0,1,-1])
    b = np.array(((1,0,2),(1,2,0))[alignment])
    h = 6*(1+r)/np.sqrt(r)-8*ca
    eps = 8/(h+np.sqrt(h*h-400))
    coefficient = eps*(ca+1j*a_sign*np.sqrt(1-ca*ca))
    matrix = np.outer(a,a)+coefficient[:,None,None]*np.outer(b,b)
    _,_,vh = np.linalg.svd(matrix)
    u = vh.conj().swapaxes(-1,-2)[...,::-1]
    c,v = np.sqrt(1-s*s),s*(g_sign*np.sqrt(1-sg*sg)+1j*sg)
    electron = c[:,None]*u[:,0]+v[:,None]*u[:,1]
    muon = -v.conj()[:,None]*u[:,0]+c[:,None]*u[:,1]
    for band,value in zip(bands,(abs(electron[:,1])**2,abs(electron[:,2])**2,abs(muon[:,2])**2)):
        np.testing.assert_allclose((band.lo+band.hi)/2,value,atol=1e-10,rtol=0)


if __name__ == "__main__":
    rng = np.random.default_rng(19501)
    rows = []
    for alignment in (0,1):
        for g_sign in (-1,1):
            for a_sign in (-1,1):
                control(alignment,g_sign,a_sign,rng)
                for width in (15,30,45):
                    rows.append(certificate(width,alignment,g_sign,a_sign))
    print(json.dumps(rows,indent=2))
