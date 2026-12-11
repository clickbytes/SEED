import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p=runpy.run_path(str(root/"2026-12-11-iter365/lift.py"))
wrap=lambda x:float(np.angle(np.exp(1j*x)))
rows=[]
for row in p["cases"]:
    k=row["target"]
    a,b=p["archived_matrices"](row).values()
    a,b=[u*np.exp(-1j*np.angle(u[:,2]))[:,None] for u in (a,b)]
    relative=np.angle(b[0,:]/a[0,:])
    np.testing.assert_allclose(b,a*np.exp(1j*relative)[None,:],atol=1e-10)
    inherited=wrap(2*relative[1])
    for light in (.5,1.,3.,5.):
        masses=np.sqrt(light*light+1e6*np.array([0,k["solar_eV2"],k["atmospheric_eV2"]]))
        coeff=[masses[i]*np.outer(a[:,i],a[:,i]) for i in range(3)]
        B,C,D=[x[0,0] for x in coeff]
        tail=abs(B)
        const=abs(C)**2+abs(D)**2
        weight=2*abs(C*D)
        phi=np.angle(C*D.conjugate())
        lo=max(-1,((max(0,3-tail))**2-const)/weight)
        hi=min(1,((3+tail)**2-const)/weight)
        assert lo<=hi
        bounds=[wrap(sign*np.arccos(q)-phi) for sign in (-1,1) for q in (lo,hi)]
        candidates=bounds+[0.,inherited,wrap(inherited/2),wrap(inherited/2+np.pi),
                           np.pi,wrap(inherited+np.pi)]
        q=min((q for q in candidates if lo-1e-12<=np.cos(q+phi)<=hi+1e-12),
              key=lambda q:max(abs(wrap(q)),abs(wrap(q-inherited))))
        A=C*np.exp(1j*q)+D
        cos=(9-abs(A)**2-tail**2)/(2*abs(A*B))
        assert abs(cos)<=1+1e-10
        light_phase=np.arccos(np.clip(cos,-1,1))-np.angle(A.conjugate()*B)
        full_a=sum(x*np.exp(1j*t) for x,t in zip(coeff,(light_phase,q,0.)))
        phases=[light_phase-2*relative[0],q-2*relative[1],0.]
        bm=b*masses[None,:]*np.exp(1j*np.array(phases))[None,:]
        full_b=bm@b.T
        assert abs(abs(full_a[0,0])-3)<1e-10
        np.testing.assert_allclose(full_a,full_b,atol=1e-10)
        np.testing.assert_allclose(np.linalg.svd(full_a,compute_uv=False),masses[::-1],atol=1e-10)
        rows.append(dict(phase=k["delta_deg"],m1_meV=light,inherited_offset_deg=float(np.degrees(inherited)),
                common_shift_deg=float(np.degrees(q)),limit_deg=float(np.degrees(max(abs(wrap(q)),
                abs(wrap(q-inherited))))),e_mu_meV=float(abs(full_a[0,1])),
                max_error_meV=float(np.max(abs(full_a-full_b)))))
print(json.dumps(rows,indent=2))
