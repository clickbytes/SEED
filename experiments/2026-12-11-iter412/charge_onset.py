"""Frozen near-onset targets fit with the 393 charged/quark controls."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
OLD=runpy.run_path(str(HERE.parent/'2026-12-11-iter393'/'complete_upper_phase.py'))
KIN=runpy.run_path(str(HERE.parent/'2026-12-11-iter398'/'onset.py'))
read,solve,legacy=(OLD[k] for k in ('read','solve','legacy'))
CHECK=OLD['OLD']['CHECK']


def reconcile_solar(x):
    # 398 computes displayed solar angle before setting the grid's global CP;
    # mass evaluation already uses the correct CP. Synchronize before display.
    grid=KIN['GRID']
    grid['solar'].__globals__['CP']=np.exp(1j*np.deg2rad(x['phase']))
    x['archived_solar_angle']=x['solar_angle']
    x['solar_angle']=float(grid['solar'](x['atm'],x['reactor']))
    assert all(lo<=v<=hi for v,(lo,hi) in zip((x['solar_angle'],x['atm'],x['reactor']),grid['LIMITS'].T))
    return x


def nearby():
    for p,r,e in product((259.38,259.42,259.46,259.50),(.03008,.03010,.03012),(.02136,.02138,.02140)):
        unit=[(r-.029)/.0018,(e-.02135)/.00085,(p-257.5)/2.7]
        if min(KIN['inequality'](unit))<=0:
            continue
        x=reconcile_solar(KIN['candidate'](unit))
        grid=KIN['GRID']
        assert all(lo<=v<=hi for v,(lo,hi) in zip((x['solar_angle'],x['atm'],x['reactor']),grid['LIMITS'].T))
        verify=grid['PREVIOUS']['masses']
        verify.__globals__.update(atm=x['atm'],reactor=x['reactor'])
        x['independent_masses_meV']=[verify(r,p,k)[1]*np.sqrt(x['DMA']/.002514) for k in (0,1)]
        if max(abs(x-3) for x in x['independent_masses_meV'])<1e-9:
            return x
    raise RuntimeError('No verified nearby target in the preregistered grid')


if __name__=='__main__':
    targets=[reconcile_solar(read(398,'output-onset.json')['best_feasible']),nearby()]
    warm=read(393,'output-complete-upper-phase.json')['cases'][1]['trials']
    starts=legacy['starts120']+legacy['starts102']
    rows=[]
    dest=HERE/'output-charge-onset.json'
    for x in targets:
        kin={'r':x['r'],'delta_deg':x['phase'],'reactor_sin2':x['reactor'],'atmospheric_sin2':x['atm'],
             'solar_sin2':x['solar_angle'],'atmospheric_eV2':x['DMA'],'solar_eV2':x['DMS']}
        solve.__globals__.update(atm=x['atm'],reactor=x['reactor'],desired=OLD['OLD']['same_positive_projector'])
        fits=[]
        for start,row in zip(starts,warm,strict=True):
            keys=('alignment','operator','signs','orientation')
            anchor=row['unit'] if all(row[k]==start[k] for k in keys) else None
            fit=solve(kin,start,anchor)
            left=legacy['INV']['up_rotation'](fit['signs'])
            fwd=legacy['audit']['forward_gate_and_determinant'](np.array(fit['physical']),left,int(fit['alignment']==120),fit['operator'],fit['signs'])
            fit['gate_decomposition']={'shared':fwd['shared_gate'],'held_out_quark':fwd['held_out_quark_residuals'],
                                       'half_heavy_mixing':fit['heavy']/2}
            if fit['verified']:
                fit['independent_signed_CP']=CHECK['compute'](fit,x['phase'],x['DMA'])
            fits.append(fit)
        best={str(a):min((f for f in fits if f['alignment']==a),key=lambda f:(not f['verified'],f['loss'])) for a in (102,120)}
        pair=all(f['verified'] for f in best.values())
        if pair:
            a,b=(f['independent_signed_CP']['aligned_signed_invariant'] for f in best.values())
            assert abs(a-b)<1e-9
        rows.append({'kinematic':x,'target':kin,'pair':pair,'best':best,'trials':fits})
        dest.write_text(json.dumps({'cases':rows},indent=2)+'\n',encoding='utf-8')
        print(x['phase'],{a:(f['loss'],f['verified']) for a,f in best.items()},flush=True)
