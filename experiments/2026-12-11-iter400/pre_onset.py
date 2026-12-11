"""Continuous cover with interval Newton on the equal-direction branch."""
from collections import Counter,deque
import gzip
import json
from pathlib import Path
import runpy

HERE=Path(__file__).resolve().parent
OLD=runpy.run_path(str(HERE.parent/'2026-12-11-iter355'/'reduced_phase.py'))
NEWTON=runpy.run_path(str(HERE.parent/'2026-12-11-iter367'/'isolate_tau.py'))['contract']
NI=NEWTON.__globals__['I']
I,dec,cut,trig=(OLD[k] for k in ('I','dec','cut','trig'))
R,A,E=OLD['B']['DOMAIN']
P=(dec('257.5').lo,dec('259.3').hi)


if __name__=='__main__':
    t=(1-I(*A))*(1-I(*E))
    start=(R,(t.lo,t.hi),E,P)
    todo=deque([(start,0,'equal_direction'),(start,0,'conjugate_direction')])
    stats=Counter()
    while todo and stats['visited']<100000:
        box,depth,branch=todo.popleft()
        stats['visited']+=1
        if branch=='equal_direction':
            narrowed,why=NEWTON(NI(*box[0]),NI(*box[1]))
            if narrowed is None:
                stats['contract_'+why]+=1
                continue
            box=box[:1]+((narrowed.lo,narrowed.hi),)+box[2:]
        cs,sn=trig(*box[3])
        cut.__globals__.update(CS=cs,SN=sn,REACTOR=I(*box[2]))
        OLD['OLD']['CHECK']['PREVIOUS']['use_trig']((cs,sn))
        remain,reason=cut(box[:2],I(*A),[branch])
        if not remain:
            stats[branch+'_'+reason]+=1
            continue
        axes=(0,2,3) if branch=='equal_direction' and box[1][1]-box[1][0]<.006 else (1,0,1,2,1,3)
        axis=axes[depth%len(axes)]
        lo,hi=box[axis]
        mid=(lo+hi)/2
        todo.extend((box[:axis]+(iv,)+box[axis+1:],depth+1,branch) for iv in ((lo,mid),(mid,hi)))
    dest=HERE/'output-pre-onset.json'
    if todo:
        with gzip.open(HERE/'remaining-pre-onset.json.gz','wt',encoding='utf-8') as f:
            json.dump(list(todo),f,separators=(',',':'))
    out={'phase':[257.5,259.3],'counts':dict(stats),'unresolved':len(todo),'certified':not todo}
    if todo:
        out['unresolved_by_direction']=dict(Counter(branch for _,_,branch in todo))
        out['unresolved_projection']=[[min(box[i][0] for box,_,_ in todo),max(box[i][1] for box,_,_ in todo)] for i in range(4)]
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(dest)
