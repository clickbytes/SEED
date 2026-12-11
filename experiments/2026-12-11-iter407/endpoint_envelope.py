"""Bound the equal-direction projection after eliminating tau by interval Newton."""
from collections import Counter,deque
import gzip
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter367'/'isolate_tau.py'))
I,dec,contract,mass,intersection = (OLD[k] for k in ('I','dec','contract','mass','intersect'))
DMA = I(dec('.002454').lo,dec('.002576').hi)
DMS = I(dec('.0000738').lo,dec('.0000762').hi)
REF = dec('.002514')


def endpoints(r,t,e,p,stats):
    flags=[]
    for mode in ('reactor','phase'):
        value=mass(r,t,e,p,mode)
        flag=0 if value is None else (1 if value.lo>0 else -1 if value.hi<0 else 0)
        flags.append(flag)
        if flag:
            stats['monotone_'+mode]+=1
            if mode=='reactor':
                e=I(e.lo if flag>0 else e.hi)
            else:
                endpoint=p[0] if flag>0 else p[1]
                p=(endpoint,endpoint)
    return mass(r,t,e,p),flags


if __name__=='__main__':
    original=HERE.parent/'2026-12-11-iter400'/'remaining-pre-onset.json.gz'
    with gzip.open(original,'rt',encoding='utf-8') as f:
        queue=json.load(f)
    assert queue and all(branch=='equal_direction' for _,_,branch in queue)
    projection=tuple((min(box[j][0] for box,_,_ in queue),max(box[j][1] for box,_,_ in queue)) for j in range(4))
    stats=Counter()
    todo=deque([(projection,0)])
    tightest=float('inf')
    while todo and stats['visited']<45000:
        box,depth=todo.popleft()
        stats['visited']+=1
        r,t,e=(I(*v) for v in box[:3]); p=box[3]
        scaled=intersection(DMA,DMS/r)
        if scaled is None:
            stats['no_common_scale']+=1
            continue
        required=3*(REF/scaled).sqrt()
        for _ in range(7):
            t2,why=contract(r,t)
            if t2 is None:
                stats['tau_'+why]+=1
                break
            shrinks=t2.hi-t2.lo<.88*(t.hi-t.lo)
            t=t2
            if not shrinks:
                break
        if t2 is None:
            continue
        box=(box[0],(t.lo,t.hi),box[2],p)
        value,flags=endpoints(r,t,e,p,stats)
        if value is not None and value.lo>required.hi:
            stats['mass_above_allowed']+=1
            tightest=min(tightest,value.lo-required.hi)
            continue
        widths=[(iv[1]-iv[0])/(projection[j][1]-projection[j][0]) for j,iv in enumerate(box)]
        # If both sensitivity signs are known the mass extremum needs no
        # reactor/phase subdivision. The tau root still depends on r.
        if flags[0]: widths[2]=0
        if flags[1]: widths[3]=0
        if widths[0]>0: widths[1]*=.18
        axis=max(range(4),key=widths.__getitem__)
        lo,hi=box[axis]; mid=(lo+hi)/2
        if not lo<mid<hi:
            stats['atomic_unresolved']+=1
            todo.appendleft((box,depth))
            break
        todo.extend((box[:axis]+(iv,)+box[axis+1:],depth+1) for iv in ((lo,mid),(mid,hi)))
    out={'prior_count':len(queue),'projection':projection,'counts':dict(stats),'unresolved':len(todo),
         'certified':not todo,'min_rejected_margin_meV':tightest if tightest<float('inf') else None}
    if todo:
        out['unresolved_projection']=[[min(box[i][0] for box,_ in todo),max(box[i][1] for box,_ in todo)] for i in range(4)]
        with gzip.open(HERE/'remaining-envelope.json.gz','wt',encoding='utf-8') as f:
            json.dump(list(todo),f,separators=(',',':'))
    dest=HERE/'output-envelope.json'
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(dest)
