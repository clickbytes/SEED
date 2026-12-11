"""Test the phase gap with both scalar requirements for the plus/plus pair."""
import gzip
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter355'/'reduced_phase.py'))
I,dec,GRID = (OLD[k] for k in ('I','dec','GRID'))
PHASE = dec('255.1').lo,dec('256.25').hi
DMA_LO,DMA_HI = .002454,.002576
DMS_LO,DMS_HI = .0000738,.0000762


def sample():
    masses = GRID['masses']
    av = np.linspace(*GRID['LIMITS'][:,1],257)
    roots,dma_hits = 0,0
    best = None
    for p in np.linspace(255.1,256.25,9):
        masses.__globals__['CP'] = np.exp(1j*np.deg2rad(p))
        for r in np.linspace(.029,.0308,13):
            for e in np.linspace(.02135,.0222,5):
                def diff(a):
                    return masses(r,a,e,0)[1][0]-masses(r,a,e,1)[1][0]
                vs = diff(av)
                for idx in np.flatnonzero(vs[:-1]*vs[1:]<0):
                    a = brentq(lambda x:diff(x)[0],av[idx],av[idx+1],xtol=1e-14)
                    roots += 1
                    mass = masses(r,a,e,0)[1][0][0]
                    dma = .002514*(3/mass)**2
                    if not DMA_LO<=dma<=DMA_HI:
                        continue
                    dma_hits += 1
                    dms = r*dma
                    if best is None or min(dms-DMS_LO,DMS_HI-dms)>best['dms_margin']:
                        best = dict(phase=p,r=r,reactor=e,atm=a,DMA=dma,DMS=dms,
                                    dms_margin=min(dms-DMS_LO,DMS_HI-dms))
    if best is not None:
        verify = GRID['PREVIOUS']['masses']
        verify.__globals__.update(atm=best['atm'],reactor=best['reactor'])
        best['independent_masses_meV'] = [verify(best['r'],best['phase'],k)[1]*np.sqrt(best['DMA']/.002514) for k in (0,1)]
        best['solar_angle'] = float(GRID['solar'](best['atm'],best['reactor']))
        assert max(abs(value-3) for value in best['independent_masses_meV'])<1e-9
    return {'numerical_roots':roots,'both_DMA_hits':dma_hits,'best':best}


def certificate():
    from collections import Counter,deque
    cut = OLD['cut']
    cut.__globals__['CS'],cut.__globals__['SN'] = OLD['trig'](*PHASE)
    OLD['OLD']['CHECK']['PREVIOUS']['use_trig']((cut.__globals__['CS'],cut.__globals__['SN']))
    a = I(*OLD['B']['DOMAIN'][1])
    t = (1-a)*(1-OLD['REACTOR'])
    todo = deque([((OLD['B']['DOMAIN'][0],(t.lo,t.hi)),0,['equal_direction','conjugate_direction'])])
    stats = Counter()
    while todo and stats['visited']<130000:
        box,depth,enabled = todo.popleft()
        stats['visited'] += 1
        remain,reason = cut(box,a,enabled)
        if not remain:
            stats[reason] += 1
            continue
        axis = (1,1,0,1,0)[depth%5]
        lo,hi = box[axis]
        mid = (lo+hi)/2
        todo.extend((box[:axis]+(iv,)+box[axis+1:],depth+1,remain) for iv in ((lo,mid),(mid,hi)))
    if todo:
        with gzip.open(HERE/'remaining-gap.json.gz','wt',encoding='utf-8') as f:
            json.dump(list(todo),f,separators=(',',':'))
    return {'counts':dict(stats),'unresolved':len(todo),'certified':not todo}


if __name__=='__main__':
    screen = sample()
    dest = HERE/'output-phase-gap.json'
    output = {'screen':screen,'certificate':None}
    dest.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    if screen['best'] is None or screen['best']['dms_margin']<=0:
        output['certificate'] = certificate()
        dest.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(dest)
