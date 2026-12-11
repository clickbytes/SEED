"""Use full gate constraints while allowing and minimizing projector residual."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter354/common_inverse.py'
wrapper = ROOT/'2026-12-11-iter360/unlike_inverse.py'
env = {'__file__':str(wrapper)}
exec(compile(wrapper.read_text().split('\nexec(compile')[0],str(wrapper),'exec'),env)
s = env['script']
s = s.replace("p[0]['signs']!=p[1]['signs'] and ", '')
s = s.replace('assert len(pairs)==2', 'assert len(pairs)==4')
a = s.index('        opt = minimize(')
b = s.index('        p,_,gate',a)
s = s[:a] + '''        def loss(u):
            delta = evaluate(tuple(u))[1]
            return 1e4*np.dot(delta,delta)

        opt = minimize(loss,x0,method='SLSQP',bounds=[(0,1)]*8,
                       constraints={'type':'ineq','fun':lambda x:1-1e-8-evaluate(tuple(x))[2]},
                       options={'maxiter':240,'ftol':1e-12})
        first_stage_score = float(max(evaluate(tuple(opt.x))[2]))
        if first_stage_score > 1:
            opt = minimize(loss,opt.x,method='SLSQP',bounds=[(0,1)]*8,
                           constraints={'type':'ineq','fun':lambda x:1-1e-4-evaluate(tuple(x))[2]},
                           options={'maxiter':160,'ftol':1e-12})
''' + s[b:]
s = s.replace('dict(moduli_residual=', '''dict(first_stage_score=first_stage_score,
                            gate_verified=bool(worst<=1 and
                                                  moduli_residual<1e-10 and j_residual<1e-10 and
                                                  all(n['jpmns_orientation']==orientation for n in neutrino)),
                            projector_l2=float(np.linalg.norm(evaluate(tuple(opt.x[:8]))[1])),
                            charged_ratio=[q['charged_ratio'] for q in checked],
                            moduli_residual=''')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
