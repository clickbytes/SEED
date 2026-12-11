"""Constrained numerical phase onset on the equal tau-direction branch."""
from functools import lru_cache
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq,minimize

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter355'/'reduced_phase.py'))
GRID = OLD['GRID']


def spectral(r,t,k):
    s = r*5/6+(1-r)*t
    c = 1+r-s
    l3 = 4/(c+np.sqrt(c*c-10*r/9)) if k==0 else 2/s
    l2 = r*l3
    eps = l3*np.sqrt(r)/6
    x = ((1+r)*l3-4-25*eps*eps)/8
    y = np.sqrt(eps*eps-x*x)
    if k==0:
        gre = 4+20*x+40*eps*eps+16*(x*x-y*y)+100*eps*eps*x
        gim = (12+32*x+100*eps*eps)*y
        mre,mim = 1+4*x,4*y
        z=(l3*mre-gre+1j*(gim-l3*mim))*(gre-l2*mre+1j*(gim-l2*mim))
    else:
        gre,gim = 4+4*x,-4*y
        z=(l3-gre+1j*gim)*(gre-l2+1j*gim)
    return z/abs(z)


@lru_cache(maxsize=256)
def tau(r):
    def product(t):
        return spectral(r,t,0)*spectral(r,t,1).conjugate()
    t = brentq(lambda t:product(t).imag,.49,.53,xtol=1e-14)
    assert product(t).real>.999999999
    return t


def candidate(q):
    r,e,p=.029+.0018*q[0],.02135+.00085*q[1],257.5+2.7*q[2]
    a = 1-tau(r)/(1-e)
    s = float(GRID['solar'](a,e))
    m = GRID['masses']
    m.__globals__['CP'] = np.exp(1j*np.deg2rad(p))
    masses = [m(r,a,e,k)[1][0][0] for k in (0,1)]
    dma = .002514*(3/masses[0])**2
    return dict(r=r,reactor=e,phase=p,atm=a,solar_angle=s,DMA=dma,DMS=r*dma,
                normalized_masses_meV=masses,scaled_masses_meV=[x*np.sqrt(dma/.002514) for x in masses])


def inequality(q,slack=0):
    x = candidate(q)
    d,y=x['DMA'],x['DMS']
    return np.array([(d-.002454)/1e-5,(.002576-d)/1e-5,(y-.0000738)/1e-7,(.0000762-y)/1e-7])-slack


if __name__=='__main__':
    trials = []
    for seed in ((.66,0,.98),(.6,.05,.97),(1,0,.9),(.5,.2,.96)):
        for slack in (0,1e-5):
            sol = minimize(lambda q:q[2],seed,bounds=[(0,1)]*3,method='SLSQP',
                           constraints={'type':'ineq','fun':lambda q:inequality(q,slack)},
                           options={'maxiter':100,'ftol':1e-11})
            x = candidate(sol.x)
            trials.append({'seed':seed,'slack':slack,'success':bool(sol.success),'message':sol.message,
                           'min_scaled_scalar_margin':float(min(inequality(sol.x))),'point':x})
    best = min((row for row in trials if row['slack']>0 and row['min_scaled_scalar_margin']>5e-6),
               key=lambda row:row['point']['phase'])['point']
    verify = GRID['PREVIOUS']['masses']
    verify.__globals__.update(atm=best['atm'],reactor=best['reactor'])
    best['independent_masses_meV'] = [verify(best['r'],best['phase'],k)[1]*np.sqrt(best['DMA']/.002514) for k in (0,1)]
    assert max(abs(value-3) for value in best['independent_masses_meV'])<1e-9
    for value,(lo,hi) in zip((best['solar_angle'],best['atm'],best['reactor']),GRID['LIMITS'].T):
        assert lo<=value<=hi
    dest=HERE/'output-onset.json'
    dest.write_text(json.dumps({'best_feasible':best,'trials':trials},indent=2)+'\n',encoding='utf-8')
    print(dest)
