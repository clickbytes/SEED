"""Independent start rectangle and decimal audit for the onset certificate."""
from collections import Counter,deque
from fractions import Fraction
import gzip
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
EN=runpy.run_path(str(ROOT/'2026-12-11-iter407'/'endpoint_envelope.py'))
OLD=runpy.run_path(str(ROOT/'2026-12-11-iter355'/'reduced_phase.py'))
I,dec,contract,intersect,endpoints=(EN[k] for k in ('I','dec','contract','intersection','endpoints'))
RR,AA,EE=OLD['B']['DOMAIN']
F=Fraction


def load(n,name):
    return json.loads((ROOT/f'2026-12-11-iter{n}'/name).read_text(encoding='utf-8-sig'))


def validate_inputs():
    for expr,lo,hi in ((EN['DMA'],'.002454','.002576'),(EN['DMS'],'.0000738','.0000762'),(EN['REF'],'.002514','.002514')):
        assert F(expr.lo)<=F(lo)<=F(hi)<=F(expr.hi)
    with gzip.open(ROOT/'2026-12-11-iter400'/'remaining-pre-onset.json.gz','rt',encoding='utf-8') as f:
        rows=json.load(f)
    projection=[[min(box[i][0] for box,_,_ in rows),max(box[i][1] for box,_,_ in rows)] for i in range(4)]
    old=load(407,'output-envelope.json')
    assert len(rows)==old['prior_count'] and projection==old['projection']
    assert all(branch=='equal_direction' for _,_,branch in rows)
    p=load(398,'output-onset.json')['best_feasible']
    r,d,e,a=map(lambda k:p[k],('r','DMA','reactor','atm'))
    assert F('.002454')<F(d)<F('.002576') and F('.0000738')<F(r)*F(d)<F('.0000762')
    assert F('.029')<F(r)<F('.0308') and F('.02135')<=F(e)<=F('.0222')
    assert F('259.34')<F(p['phase'])<F('259.34681')
    replay=OLD['GRID']['PREVIOUS']['masses']
    replay.__globals__.update(atm=a,reactor=e)
    m=[replay(r,p['phase'],k)[1]*np.sqrt(d/.002514) for k in (0,1)]
    assert max(abs(value-3) for value in m)<1e-10
    return {'saved_400_rows':len(rows),'saved_407_projection_exact_match':True,'witness_masses_meV':m,
            'witness_phase_deg':p['phase'],'reactor_stored_offset_from_decimal_floor':float(F(e)-F('.02135'))}


def cover(lo,hi,branch):
    ts=(1-I(*AA))*(1-I(*EE))
    initial=(RR,(ts.lo,ts.hi),EE,(dec(lo).lo,dec(hi).hi))
    todo=deque([initial]); counts=Counter(); least=float('inf')
    while todo and counts['visited']<30000:
        box=todo.popleft(); counts['visited']+=1
        r,t,e=(I(*v) for v in box[:3]); p=box[3]
        flags=(0,0)
        if branch=='equal_direction':
            scale=intersect(EN['DMA'],EN['DMS']/r)
            if scale is None:
                counts['scale']+=1; continue
            mmax=(3*(EN['REF']/scale).sqrt()).hi
            for _ in range(7):
                t2,why=contract(r,t)
                if t2 is None:
                    counts[why]+=1; break
                shrinks=t2.hi-t2.lo<.88*(t.hi-t.lo)
                t=t2
                if not shrinks: break
            if t2 is None: continue
            box=(box[0],(t.lo,t.hi),box[2],p)
            try:
                bound,flags=endpoints(r,t,e,p,counts)
            except (AssertionError,ZeroDivisionError):
                bound=None
            if bound is not None and bound.lo>mmax:
                counts['bound']+=1
                least=min(least,bound.lo-mmax)
                continue
        else:
            OI=OLD['I']; g=OLD['cut']
            cs,sn=OLD['trig'](*p)
            g.__globals__.update(REACTOR=OI(*box[2]),CS=cs,SN=sn)
            OLD['OLD']['CHECK']['PREVIOUS']['use_trig']((cs,sn))
            remains,reason=g(box[:2],OI(*AA),[branch])
            if not remains:
                counts[reason]+=1; continue
        width=[(x[1]-x[0])/(q[1]-q[0]) for x,q in zip(box,initial)]
        if branch=='equal_direction':
            width[1]*=.60 if t.hi-t.lo>.006 else .18
            if flags[0]: width[2]=0
            if flags[1]: width[3]=0
        else:
            width[1]*=4
        j=max(range(4),key=width.__getitem__)
        low,high=box[j]; mid=(low+high)/2
        if not low<mid<high:
            todo.appendleft(box); break
        todo.extend(box[:j]+(v,)+box[j+1:] for v in ((low,mid),(mid,high)))
    if todo:
        with gzip.open(HERE/f'remaining-{lo}-{hi}-{branch}.json.gz','wt',encoding='utf-8') as f:
            json.dump(list(todo),f,separators=(',',':'))
    result={'phase':[lo,hi],'branch':branch,'counts':dict(counts),'unresolved':len(todo),
            'min_bound_gap_meV':least if np.isfinite(least) else None}
    if todo:
        proj=[[min(x[j][0] for x in todo),max(x[j][1] for x in todo)] for j in range(4)]
        result['remaining_projection']=proj
        if (lo,hi)==('257.5','259.3'):
            prior=load(407,'output-envelope.json')
            result['covered_by_407']=prior['certified'] and all(a<=c<=d<=b for (c,d),(a,b) in zip(proj,prior['projection']))
    return result


if __name__=='__main__':
    dest=HERE/'output-audit-onset.json'
    out={'inputs':validate_inputs(),'covers':[]}
    for lo,hi in (('257.5','259.3'),('259.3','259.34')):
        for branch in ('conjugate_direction','equal_direction'):
            summary=cover(lo,hi,branch)
            out['covers'].append(summary)
            dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
            print(summary,flush=True)
