import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p = runpy.run_path(str(root / "2026-12-11-iter365/lift.py"))
    src = runpy.run_path(str(root / "2026-12-11-iter252/enclose.py"))
I, dec, mul = (src[k] for k in ("I","dec","product"))


def mod(z):
    a = z[0].square()+z[1].square()
    return I(max(0,a.lo),a.hi).sqrt()


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(s,a):
    return s*a[0],s*a[1]


def boxed(z):
    return tuple(I(float(q))+I(-1e-11,1e-11) for q in (z.real,z.imag))


rows=[]
target = globals().get("ee_window",("3","3"))
target_ee = I(dec(target[0]).lo,dec(target[1]).hi)
for row in p["cases"]:
    k = row["target"]
    for mass in globals().get("mass_slices",(3,5)):
        light = I(*mass) if isinstance(mass,tuple) else I(mass)
        bounds = [light, (light.square()+dec(str(k["solar_eV2"]))*1000000).sqrt(),
                  (light.square()+dec(str(k["atmospheric_eV2"]))*1000000).sqrt()]
        for deg, tmax in globals().get("phase_caps",((15,.132),(30,.268),(45,.415))):
            by_alignment={}
            for idx,u in p["archived_matrices"](row).items():
                cc=[[scale(m,boxed(u[0,i]*u[j,i])) for i,m in enumerate(bounds)] for j in (0,1)]
                A0,A1,A2=cc[0]
                B0,B1,B2=cc[1]
                norms=[]
                ts=np.linspace(-tmax,tmax,globals().get("n_segments",4096)+1)
                for lo,hi in zip(ts[:-1],ts[1:]):
                    t=I(float(lo),float(hi))
                    spin=((1-t.square())/(1+t.square()),2*t/(1+t.square()))
                    a=add(mul(A1,spin),A2)
                    b=add(mul(B1,spin),B2)
                    norm_a,norm_b=mod(a),mod(A0)
                    if globals().get("tighten_triangles",False):
                        if ((norm_a+norm_b).hi<target_ee.lo or
                            (norm_a-norm_b).lo>target_ee.hi or (norm_b-norm_a).lo>target_ee.hi):
                            continue
                        base_e,tail_e=mod(b),mod(B0)
                        e_lo=max(0,(base_e-tail_e).lo,(tail_e-base_e).lo)
                        e_hi=(base_e+tail_e).hi
                    else:
                        e_lo,e_hi=0,float("inf")
                    if min(norm_a.lo,norm_b.lo)<=0:
                        norms.append(I(e_lo,min(e_hi,(mod(b)+mod(B0)).hi)))
                        continue
                    cosine=(target_ee.square()-norm_a.square()-norm_b.square())/(2*norm_a*norm_b)
                    if cosine.lo>1 or cosine.hi< -1:
                        continue
                    cosine=I(max(-1,cosine.lo),min(1,cosine.hi))
                    s=1-cosine.square()
                    sine=I(max(0,s.lo),max(0,s.hi)).sqrt()
                    unit=scale(1/(norm_a*norm_b),mul(a,(A0[0],-A0[1])))
                    for sign in (-1,1):
                        z=mul(unit,(cosine,sign*sine))
                        enclosure=mod(add(b,mul(B0,z)))
                        lo_b,hi_b=max(e_lo,enclosure.lo),min(e_hi,enclosure.hi)
                        if lo_b<=hi_b:
                            norms.append(I(lo_b,hi_b))
                assert norms
                by_alignment[idx]=[min(q.lo for q in norms),max(q.hi for q in norms)]
                if not isinstance(mass,tuple):
                    archived = next(v for v in p["rows"] if v["delta_deg"]==k["delta_deg"]
                                    and v["m1_meV"]==mass)["emu_meV"][idx]
                    assert all(by_alignment[idx][0] <= x <= by_alignment[idx][1] for x in archived)
            rows.append(dict(delta_deg=k["delta_deg"],m1_meV=mass,max_shift_deg=deg,
                emu_enclosure_meV=by_alignment,
                gap_lower_meV=(I(by_alignment[120][0])-I(by_alignment[102][1])).lo))
print(json.dumps(rows,indent=2))
