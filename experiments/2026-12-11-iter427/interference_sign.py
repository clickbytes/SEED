"""Directed electron interference sign on the exact 425 rectangle."""
from collections import Counter,deque
import gzip
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
OLD=runpy.run_path(str(HERE.parent/'2026-12-11-iter331'/'same_sign_bands.py'))
B,GRID,trig=(OLD[k] for k in ('B','GRID','trig'))
I,dec,cmul=(B[k] for k in ('I','dec','product'))
SPEC=(('.029','.0308'),('.438','.455'),('.02134','.02362'),('.309','.324'),('254.9','259.3'))
BOX=tuple((dec(lo).lo,dec(hi).hi) for lo,hi in SPEC)


def bound(box,conditioned):
    r,a,e,s=(I(*j) for j in box[:4]); cs,sn=trig(*box[4])
    a_term=a; b_term=(1-a)*e
    if conditioned:
        solar=s*a_term+(1-s)*b_term-2*(s*(1-s)*a_term*b_term).sqrt()*cs
        rhs=I(1)/6
        if solar.lo>rhs.hi or solar.hi<rhs.lo:
            return None,'E17'
    pref=s.sqrt()*(1-a).sqrt()*e.sqrt()
    vt2=(-(1-s).sqrt()*a.sqrt()-pref*cs,-pref*sn)
    v=cmul((cs,sn),(vt2[0],-vt2[1]))
    factor=cmul(v,v)
    out=[]
    for align,sign in ((0,1),(1,-1)):
        spec=B['spectral'](r,a,e,align)
        if spec is None:
            return None,'intrinsic'
        z=cmul(factor,(spec[0],sign*spec[1]))
        # On E17 the magnitude of the electron factor is tau2. Normalizing
        # directly by the product modulus also supports the relaxed rectangle.
        modulus_sq=z[0].square()+z[1].square()
        if modulus_sq.lo<=0:
            return None,None
        out.append(z[1]/modulus_sq.sqrt()*s*(1-e)*e)
    return out,None


def controls():
    func=GRID['masses']; count=0
    for r,a,e,p in product((.029,.0299,.0308),(.438,.446,.455),(.02134,.02248,.02362),(254.9,257,259.3)):
        func.__globals__['CP']=np.exp(1j*np.deg2rad(p))
        s=float(GRID['solar'](a,e))
        if not .309<=s<=.324:
            continue
        values,_=bound(tuple((dec(str(v)).lo,dec(str(v)).hi) for v in (r,a,e,s,p)),False)
        for align,sign in ((0,1),(1,-1)):
            target=func(r,a,e,align)[sign][1][0].imag
            approx=(values[align].lo+values[align].hi)/2
            assert abs(approx-target)<2e-10,(align,sign,approx,target)
            count+=1
    return count


def cover(conditioned):
    todo=deque([BOX]); stats=Counter(); minima=[float('inf'),float('inf')]
    while todo and stats['visited']<50000:
        box=todo.popleft(); stats['visited']+=1
        out,reason=bound(box,conditioned)
        if reason:
            stats[reason]+=1; continue
        if out is not None and out[0].lo>0 and out[1].hi<0:
            stats['opposite']+=1
            minima[0]=min(minima[0],out[0].lo)
            minima[1]=min(minima[1],-out[1].hi)
            continue
        axis=max(range(5),key=lambda j:(box[j][1]-box[j][0])/(BOX[j][1]-BOX[j][0]))
        lo,hi=box[axis]; mid=(lo+hi)/2
        todo.extend(box[:axis]+(iv,)+box[axis+1:] for iv in ((lo,mid),(mid,hi)))
    return {'conditioned':conditioned,'counts':dict(stats),'unresolved':len(todo),
            'min_abs_ImE':[x if np.isfinite(x) else None for x in minima]},list(todo)


if __name__=='__main__':
    n=controls()
    result,queue=cover(False)
    rows=[result]
    if queue:
        with gzip.open(HERE/'remaining-rectangle.json.gz','wt',encoding='utf-8') as f: json.dump(queue,f)
        result,queue=cover(True)
        rows.append(result)
        if queue:
            with gzip.open(HERE/'remaining-E17.json.gz','wt',encoding='utf-8') as f: json.dump(queue,f)
    dest=HERE/'output-interference-sign.json'
    dest.write_text(json.dumps({'decimal_domains':SPEC,'Takagi_controls':n,'covers':rows},indent=2)+'\n',encoding='utf-8')
    print(dest)
