"""Track the relaxed-projector continuation with common CKM unchanged."""
from pathlib import Path

PATH = Path(__file__).resolve().parents[1]
base = PATH / '2026-12-11-iter354/common_inverse.py'
wrapper = PATH / '2026-12-11-iter360/unlike_inverse.py'
setup = wrapper.read_text().split('\nexec(compile')[0]
env = {'__file__':str(wrapper)}
exec(compile(setup,str(wrapper),'exec'),env)
s = env['script']
s = s.replace('for frac in [0,.5,1]:','for tol in [0,1e-5,5e-5,1e-4,5e-4,.001,.002,.004,.008]:\n        frac = .5')
s = s.replace('        opt = minimize', '        if results:\n            x0 = np.array(results[-1]["unit"])\n        opt = minimize')
s = s.replace("{'type':'eq','fun':lambda x:evaluate(tuple(x[:8]))[1]},",
              "({'type':'eq','fun':lambda x:evaluate(tuple(x[:8]))[1]} if not tol else\n"
              "                        {'type':'ineq','fun':lambda x:tol-np.r_[evaluate(tuple(x[:8]))[1],-evaluate(tuple(x[:8]))[1]]}),")
s = s.replace('        results.append(dict(moduli_residual=', '''        qn = ['Vus','down_mass_ratio','charged_mass_ratio','s12','s23','s13']
        hn = ['alpha','gamma','R_CKM']
        keys = [f'{name}:{i}:{sign}' for sign in ('high','low') for i in range(2) for name in qn]
        keys.extend(f'{name}:{i}:{sign}' for sign in ('high','low') for i in range(2) for name in hn)
        keys += ['heavy:0','heavy:1']
        active = sorted(((name,float(v)) for name,v in zip(keys,gate)),key=lambda x:-x[1])[:9]
        results.append(dict(tolerance=tol,active=active,charged_ratio=[q['charged_ratio'] for q in checked],
                            relaxed_verified=bool(max(abs(evaluate(tuple(opt.x[:8]))[1]))<=tol+1e-9 and
                                                  moduli_residual<1e-10 and j_residual<1e-10 and
                                                  all(n['jpmns_orientation']==orientation for n in neutrino)),
                            moduli_residual=''')
s = s.replace("[fit(p) for p in pairs]", "[fit(pairs[1])]")
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
