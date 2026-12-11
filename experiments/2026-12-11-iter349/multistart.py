"""Multistart on the exact archived 317 crossing."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / '2026-12-11-iter344/five_contrasts.py'
env = {'__file__':str(source)}
# Reuse the chart, without rerunning the archived top-level experiment.
exec(compile(source.read_text().split('\nprint(json.dumps')[0],str(source),'exec'),env)
chart, scales = env['chart'], env['scales']
archive = json.loads((ROOT / '2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))
block = archive[1]


def fit(pair):
    fs = []
    for row in pair:
        # 344 chart uses a global operator captured inside the callable.
        env['op'] = row['operator']
        fs.append(chart(block,row))
    assert pair[0]['operator']==pair[1]['operator']
    x0 = np.r_[pair[0]['unit'],pair[1]['unit']]

    @lru_cache(maxsize=32)
    def evaluate(key):
        a,b = fs[0][0](key[:4]),fs[1][0](key[4:])
        return (a[0]-b[0])/scales,np.r_[a[1],b[1]]

    def replay(x):
        a,b = fs[0][1](x[:4]),fs[1][1](x[4:])
        d = (np.array(a['quantities'])-b['quantities'])/scales
        return {'verified':bool(a['verified'] and b['verified']),
                'max_normalized':float(max(abs(d))), 'normalized':d.tolist(),
                'raw':(d*scales).tolist(),'replay':[a,b]}

    def limits(w):
        d,m = evaluate(tuple(w[:8]))
        return np.r_[w[8]-d,w[8]+d,m-1e-8]

    start = replay(x0)
    assert start['verified']
    opt = minimize(lambda v:v[8],np.r_[x0,start['max_normalized']],method='SLSQP',
                   bounds=[(0,1)]*8+[(0,None)],constraints={'type':'ineq','fun':limits},
                   options={'maxiter':180,'ftol':1e-12})
    end = replay(opt.x[:8])
    return {'signs':[x['signs'] for x in pair],'start':start,'end':end,
            'iterations':opt.nit,'success':bool(opt.success),'message':str(opt.message)}


rows = [[t for t in block['trials'] if t['verified'] and t['alignment']==a] for a in (102,120)]
pairs = list(product(*rows))
assert len({tuple(a['unit']+b['unit']) for a,b in pairs})>=8
results = [fit(p) for p in pairs]
ends = [r['end'] for r in results if r['end']['verified']]
print(json.dumps({'target':block['target'],'reactor':block['reactor_sin2'],
                  'atmospheric_sin2':block['atmospheric_sin2'],'starts':len(results),
                  'verified_ends':len(ends),'exact_ends':sum(e['max_normalized']<1e-8 for e in ends),
                  'best_verified':min(ends,key=lambda e:e['max_normalized']) if ends else None,
                  'results':results},indent=2))
