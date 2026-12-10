"""Outward interval exclusion of real charged-lepton rotation in reduced CSD2."""

import json
import math
import runpy
from pathlib import Path

import numpy as np


FIT = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter181" / "joint_fit.py"))


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=float)

    @classmethod
    def rounded(cls, low, high):
        return cls(np.nextafter(low,-np.inf),np.nextafter(high,np.inf))

    def __neg__(self):
        return Interval(-self.hi,-self.lo)

    def __add__(self, other):
        other = other if isinstance(other,Interval) else Interval(other)
        return self.rounded(self.lo+other.lo,self.hi+other.hi)

    __radd__ = __add__

    def __sub__(self,other):
        return self + (-other)

    def __rsub__(self,other):
        return -self + other

    def __mul__(self,other):
        other = other if isinstance(other,Interval) else Interval(other)
        p = np.stack(np.broadcast_arrays(self.lo*other.lo,self.lo*other.hi,
                                         self.hi*other.lo,self.hi*other.hi))
        return self.rounded(p.min(axis=0),p.max(axis=0))

    __rmul__ = __mul__

    def __truediv__(self,other):
        other = other if isinstance(other,Interval) else Interval(other)
        if np.any((other.lo<=0)&(other.hi>=0)):
            raise ValueError("division by an interval containing zero")
        return self * self.rounded(1/other.hi,1/other.lo)

    def __rtruediv__(self,other):
        return Interval(other)/self

    def square(self):
        a,b = self.lo**2,self.hi**2
        low = np.where((self.lo<=0)&(self.hi>=0),0,np.minimum(a,b))
        return self.rounded(low,np.maximum(a,b))

    def sqrt(self):
        if np.any(self.lo<0):
            raise ValueError("negative square root interval")
        return self.rounded(np.sqrt(self.lo),np.sqrt(self.hi))


def charged_bound():
    # Enclose the elementary trig/exp endpoint constants with extra padding.
    r = Interval(math.tan(0.2169)**2-1e-14, math.tan(0.2241)**2+1e-14)
    tangent = Interval(0.2016-1e-14,0.2148+1e-14)
    s2 = tangent.square()/(1+tangent.square())
    z2 = r.square()*(1-s2)+s2
    y = r/z2.sqrt()
    x2 = 1+r.square()-z2-y.square()
    factor = Interval(math.exp(-0.02)-1e-14,math.exp(0.02)+1e-14)
    e12,e21,e22 = 2*y*factor,1.5*z2.sqrt()/factor,6*x2.sqrt()
    gap = e21.square()+e22.square()-e12.square()
    off = e12*e22
    upper = float((2*off/(gap+(gap.square()+4*off.square()).sqrt())).hi)
    assert upper < 0.10
    return upper


def probabilities(r,ca,s,alignment,sign):
    h = 6*(1+r)/r.sqrt()-8*ca
    eps = 8/(h+(h.square()-400).sqrt())
    trace = 4+25*eps.square()+8*eps*ca
    heavy = trace/(1+r)
    u,v = (1-s.square()).sqrt(),sign*s

    def row(x,y):
        p0 = (2*x-y).square()/6
        bv = x if alignment==0 else x+2*y
        norm = 2*y.square()+5*(eps*bv).square()+(-4 if alignment==0 else 4)*eps*ca*y*bv
        p3 = (norm/heavy-r*(1-p0))/(1-r)
        return 1-p0-p3,p3

    e2,e3 = row(u,v)
    _,mu3 = row(-v,u)
    return e2,e3,mu3


def certificate(alignment,sign):
    target,width = FIT["PRIOR"]["TARGET"][:3],FIT["PRIOR"]["WIDTH"][:3]
    lower,upper = target-2*width-1e-14,target+2*width+1e-14
    original_lo = np.array([0.0290-1e-14,-1.,0.])
    original_hi = np.array([0.0308+1e-14,1.,0.10])
    lo,hi = original_lo[None,:],original_hi[None,:]
    visited = 0
    deepest = 0
    for depth in range(25):
        if not len(lo):
            break
        deepest = depth
        visited += len(lo)
        e2,e3,mu3 = probabilities(*(Interval(lo[:,i],hi[:,i]) for i in range(3)),alignment,sign)
        den = 1-e3
        constraints = (e3-lower[2],upper[2]-e3,e2-lower[0]*den,upper[0]*den-e2,
                       mu3-lower[1]*den,upper[1]*den-mu3)
        possible = np.logical_and.reduce([item.hi>=0 for item in constraints])
        lo,hi = lo[possible],hi[possible]
        if depth==24 or not len(lo):
            break
        axis = np.argmax((hi-lo)/(original_hi-original_lo),axis=1)
        index = np.arange(len(lo))
        mid = (lo[index,axis]+hi[index,axis])/2
        h1,l2 = hi.copy(),lo.copy()
        h1[index,axis],l2[index,axis] = mid,mid
        lo,hi = np.vstack((lo,l2)),np.vstack((h1,hi))
    return {"alignment": alignment,"sign":sign,"visited":visited,
            "deepest_level":deepest,"unresolved":len(lo)}


def control(alignment,sign,rng):
    r,ca,s = rng.uniform([0.029,-1,0],[0.0308,1,0.1],size=(4096,3)).T
    e2,e3,mu3 = probabilities(Interval(r),Interval(ca),Interval(s),alignment,sign)
    a = np.array([0,1,-1])
    b = np.array(((1,0,2),(1,2,0))[alignment])
    h = 6*(1+r)/np.sqrt(r)-8*ca
    eps = 8/(h+np.sqrt(h*h-400))
    matrix = np.outer(a,a)+(eps*np.exp(1j*np.arccos(ca)))[:,None,None]*np.outer(b,b)
    _,_,vh = np.linalg.svd(matrix)
    u = vh.conj().swapaxes(-1,-2)[...,::-1]
    c,v = np.sqrt(1-s*s),sign*s
    electron = c[:,None]*u[:,0]+v[:,None]*u[:,1]
    muon = -v[:,None]*u[:,0]+c[:,None]*u[:,1]
    for band,values in ((e2,abs(electron[:,1])**2),(e3,abs(electron[:,2])**2),
                        (mu3,abs(muon[:,2])**2)):
        np.testing.assert_allclose((band.lo+band.hi)/2,values,atol=1e-10,rtol=0)


if __name__ == "__main__":
    upper = charged_bound()
    rng = np.random.default_rng(19401)
    results = []
    for alignment in (0,1):
        for sign in (-1,1):
            control(alignment,sign,rng)
            results.append(certificate(alignment,sign))
    print(json.dumps({"upper_charged_tangent":upper,"cases":results},indent=2))
