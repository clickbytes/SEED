"""Resume exact serialized depth-17 covers without rebuilding their parent trees."""
from pathlib import Path
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
prior = ROOT/'2026-12-11-iter403/restart_centered_cover.py'
env = {'__file__':str(prior)}
exec(compile(prior.read_text().split('\nops = ',1)[0],str(prior),'exec'),env)
initial,schedule,decode,expand,reject,kit = [env[k] for k in ('initial','schedule','decode','expand','reject','kit')]


def archive(i,name,op,only=None):
    data = json.loads((ROOT/f'2026-12-11-iter{i}'/name).read_text(encoding='utf-8-sig'))
    np.testing.assert_array_equal(initial,np.array(data['root']))
    assert schedule==data['schedule']
    return [q for q in data['results'] if q['operator']==list(op) and (only is None or q['alignment']==only)]


def resume(row):
    a,o,op = int(row['alignment']==120),row['orientation'],row['operator']
    P,_ = kit['K']['desired'](kit['old']['target'],a,o)
    codes = np.array(row['covers']['17']['codes'],dtype=np.int64)
    boxes = decode(codes,17)
    assert len(codes)==row['levels'][17]['unresolved'] and not np.any(reject(boxes,op,P,o))
    steps = [dict(depth=17,tested=len(codes),unresolved=len(codes))]
    for level in range(17,21):
        boxes,codes = expand(boxes,codes,level)
        n = len(codes)
        if n:
            keep = ~reject(boxes,op,P,o)
            boxes,codes = boxes[keep],codes[keep]
        steps.append(dict(depth=level+1,tested=n,unresolved=len(codes)))
    order = np.argsort(codes)
    boxes,codes = boxes[order],codes[order]
    np.testing.assert_array_equal(decode(codes,21),boxes)
    return dict(alignment=row['alignment'],orientation=o,operator=op,steps=steps,
                cover=dict(depth=21,codes=codes.tolist(),projections=[boxes[:,0].min(axis=0).tolist(),
                           boxes[:,1].max(axis=0).tolist()] if len(codes) else []))


rows = archive(403,'output-restart-cover.txt',(4.5,3,2/3))+archive(418,'output-remaining-restarts.txt',(3,.5,1.5),120)
assert len(rows)==6
print(json.dumps({'axes':['y','z','t'],'root':initial.tolist(),'schedule':schedule,
                  'encoding':'read depth bits highest first, 0 lower and 1 upper',
                  'results':[resume(row) for row in rows]},indent=2))
