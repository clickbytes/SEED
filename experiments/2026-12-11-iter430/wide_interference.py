"""Extend the directed electron-sign check to the original 314 angle gates."""
from collections import Counter,deque
import gzip
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
OLD=runpy.run_path(str(HERE.parent/'2026-12-11-iter427'/'interference_sign.py'))
I,dec,GRID,bound,B,trig=(OLD[k] for k in ('I','dec','GRID','bound','B','trig'))
SPEC=(('.029','.0308'),('.438','.502'),('.02134','.02362'),('.2954','.3222'),('254.9','259.3'))
BOX=tuple((dec(lo).lo,dec(hi).hi) for lo,hi in SPEC)


def point(r,a,e,s,p):
    out,why=bound(tuple((dec(str(v)).lo,dec(str(v)).hi) for v in (r,a,e,s,p)),False)
    if out is None:
        return None
    return {'coords':[r,a,e,s,p],'ImE_bounds':[[x.lo,x.hi] for x in out]}


def scan():
    m=GRID['masses']; count=0; opposite=0; minima=[float('inf'),float('inf')]; counter=None; relaxed=None
    for r,a,e,p in product(np.linspace(.02905,.03075,5),np.linspace(.4381,.5019,17),
                           np.linspace(.02135,.02361,7),np.linspace(254.91,259.29,11)):
        m.__globals__['CP']=np.exp(1j*np.deg2rad(p))
        s=float(GRID['solar'](a,e))
        if relaxed is None:
            for x in (.2955,.3221):
                one=point(r,a,e,x,p)
                if one and (one['ImE_bounds'][0][1]<0 or one['ImE_bounds'][1][0]>0): relaxed=one; break
        if not .2954<=s<=.3222:
            continue
        one,two=(m(r,a,e,k)[sign] for k,sign in ((0,1),(1,-1)))
        if not np.isfinite(one[0][0]+two[0][0]):
            continue
        x,y=one[1][0].imag,two[1][0].imag
        count+=1; opposite+=bool(x>0>y)
        minima[0]=min(minima[0],x); minima[1]=min(minima[1],-y)
        if (x<=0 or y>=0) and counter is None:
            counter=point(r,a,e,s,p)
            counter.update({'Takagi_ImE':[x,y],'mee_at_reference_meV':[one[0][0],two[0][0]]})
    return {'E17_comparisons':count,'E17_opposite':opposite,'min_signed':minima,'E17_counterexample':counter,
            'relaxed_counterexample':relaxed}


def cover(conditioned):
    todo=deque([BOX]); stats=Counter(); minima=[float('inf'),float('inf')]
    while todo and stats['visited']<50000:
        box=todo.popleft(); stats['visited']+=1
        if conditioned:
            OLD['OLD']['use_trig'](trig(*box[4]))
            root=B['solar_bounds'](*box[1],*box[2])
            if root is None:
                stats['E17']+=1; continue
            s=(max(root.lo,box[3][0]),min(root.hi,box[3][1]))
            if s[0]>s[1]:
                stats['E17']+=1; continue
            box=box[:3]+(s,)+box[4:]
        out,reason=bound(box,conditioned)
        if reason:
            stats[reason]+=1; continue
        if out is not None and out[0].lo>0 and out[1].hi<0:
            stats['opposite']+=1
            minima[0]=min(minima[0],out[0].lo); minima[1]=min(minima[1],-out[1].hi)
            continue
        axis=max(range(5),key=lambda j:(box[j][1]-box[j][0])/(BOX[j][1]-BOX[j][0]))
        lo,hi=box[axis]; mid=(lo+hi)/2
        todo.extend(box[:axis]+(iv,)+box[axis+1:] for iv in ((lo,mid),(mid,hi)))
    if todo:
        with gzip.open(HERE/f'remaining-{conditioned}.json.gz','wt',encoding='utf-8') as f: json.dump(list(todo),f)
    return {'conditioned':conditioned,'counts':dict(stats),'unresolved':len(todo),
            'min_abs_ImE':[x if np.isfinite(x) else None for x in minima]}


if __name__=='__main__':
    sample=scan()
    out={'decimal_domains':SPEC,'sample':sample,'covers':[]}
    dest=HERE/'output-wide-interference.json'
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    for name in ('relaxed_counterexample','E17_counterexample'):
        if sample[name] is None:
            out['covers'].append(cover(name.startswith('E17')))
            dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
            if out['covers'][-1]['unresolved']==0:
                break
    print(dest)
