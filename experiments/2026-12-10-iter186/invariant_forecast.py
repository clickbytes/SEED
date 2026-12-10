"""Reproduce the exact and stressed CSD2 invariant forecast enclosures."""

import json

import numpy as np


BOX = np.array([(0.2893, 0.3295), (0.435, 0.584), (0.02064, 0.02418)])
T = 1/6


def variance_bounds(lo, hi):
    a,b = lo*(1-lo), hi*(1-hi)
    return np.minimum(a,b), np.where((lo <= 0.5) & (hi >= 0.5), 0.25, np.maximum(a,b))


def enclosure(t_low, t_high):
    edges = [np.linspace(lo,hi,65) for lo,hi in BOX]
    xl,yl,zl = np.meshgrid(*(edge[:-1] for edge in edges),indexing="ij",sparse=True)
    xh,yh,zh = np.meshgrid(*(edge[1:] for edge in edges),indexing="ij",sparse=True)
    lo_num = xl*yl + (1-xh)*(1-yh)*zl-t_high
    hi_num = xh*yh + (1-xl)*(1-yl)*zh-t_low
    vx0,vx1 = variance_bounds(xl,xh)
    vy0,vy1 = variance_bounds(yl,yh)
    lo_den,hi_den = 2*np.sqrt(vx0*vy0*zl),2*np.sqrt(vx1*vy1*zh)
    lo = min((lo_num/lo_den).min(),(lo_num/hi_den).min())
    hi = max((hi_num/lo_den).max(),(hi_num/hi_den).max())
    # Padding is much larger than the rounding error of these small products.
    lo,hi = float(lo-1e-12), float(hi+1e-12)
    folded = np.degrees(np.arccos(np.clip([hi,lo],-1,1))).tolist()
    return {"cosine": [lo,hi], "degrees": [folded,[360-folded[1],360-folded[0]]]}


def cosine(x,y,z,t):
    return (x*y+(1-x)*(1-y)*z-t)/(2*np.sqrt(x*(1-x)*y*(1-y)*z))


if __name__ == "__main__":
    epsilon = np.radians(1)
    a,b = np.sqrt(T),np.sqrt(1-T)
    low,high = (a*np.cos(epsilon)-b*np.sin(epsilon))**2,(a*np.cos(epsilon)+b*np.sin(epsilon))**2
    rng = np.random.default_rng(18601)
    inputs = rng.uniform(BOX[:,0],BOX[:,1],size=(100000,3)).T
    v = rng.normal(size=(100000,2))+1j*rng.normal(size=(100000,2))
    v /= np.linalg.norm(v,axis=1)[:,None]
    tilt = rng.uniform(0,epsilon,100000)
    rotated = abs(a*np.cos(tilt)+b*np.sin(tilt)*v[:,0])**2
    assert np.all((rotated>=low) & (rotated<=high))
    exact,stressed = enclosure(T,T), enclosure(low,high)
    for band,value in ((exact,T),(stressed,rotated)):
        test = cosine(*inputs,value)
        assert test.min() >= band["cosine"][0] and test.max() <= band["cosine"][1]
    central = float(np.degrees(np.arccos(cosine(0.3088,0.470,0.02248,T))))
    print(json.dumps({"T_exact":T,"T_stressed":[low,high],"central":[central,360-central],
                      "exact":exact,"stressed":stressed},indent=2))
