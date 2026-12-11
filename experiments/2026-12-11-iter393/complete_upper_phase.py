"""Full charged/quark tests of the two frozen 391 same-sign witnesses."""
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter335'/'equal_invariant_completion.py'))
read,solve,legacy = (OLD[k] for k in ('read','SOLVE','LEGACY'))


if __name__=='__main__':
    samples = read(391,'output-upper-phase.json')
    warm = read(342,'output-complete-marginal.json')['trials']
    starts = legacy['starts120']+legacy['starts102']
    output = []
    dest = HERE/'output-complete-upper-phase.json'
    for label in ('screen','interior_confirmation'):
        x = samples.get(label,{}).get('best')
        if x is None or x['dms_margin']<=0:
            continue
        kin = {'r':x['r'],'delta_deg':x['phase'],'reactor_sin2':x['reactor'],'atmospheric_sin2':x['atm'],
               'solar_sin2':x['solar_angle'],'atmospheric_eV2':x['DMA'],'solar_eV2':x['DMS']}
        solve.__globals__.update(atm=x['atm'],reactor=x['reactor'],desired=OLD['same_positive_projector'])
        fits = []
        for start,row in zip(starts,warm,strict=True):
            keys = ('alignment','operator','signs','orientation')
            anchor = row['unit'] if all(row[k]==start[k] for k in keys) else None
            fit = solve(kin,start,anchor)
            p = np.array(fit['physical'])
            left = legacy['INV']['up_rotation'](fit['signs'])
            fwd = legacy['audit']['forward_gate_and_determinant'](p,left,int(fit['alignment']==120),fit['operator'],fit['signs'])
            fit['gate_decomposition'] = {'shared':fwd['shared_gate'],'held_out_quark':fwd['held_out_quark_residuals'],
                                         'half_heavy_mixing':fit['heavy']/2}
            if fit['verified']:
                fit['independent_signed_CP'] = OLD['CHECK']['compute'](fit,x['phase'],x['DMA'])
            fits.append(fit)
        best = {str(a):min((f for f in fits if f['alignment']==a),key=lambda f:(not f['verified'],f['loss'])) for a in (102,120)}
        pair = all(f['verified'] for f in best.values())
        if pair:
            a,b = (f['independent_signed_CP']['aligned_signed_invariant'] for f in best.values())
            assert abs(a-b)<1e-9
        output.append({'label':label,'target':kin,'pair':pair,'best':best,'trials':fits})
        dest.write_text(json.dumps({'cases':output},indent=2)+'\n',encoding='utf-8')
        print(label,{a:(f['loss'],f['verified']) for a,f in best.items()},flush=True)
