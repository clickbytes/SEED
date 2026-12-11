"""Outward unitarity-triangle conditions on the reduced charged chart."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
previous = ROOT/'2026-12-11-iter385/contracted_orientation.py'
ctx = {'__file__':str(previous)}
exec(compile(previous.read_text().rsplit('\nexec(compile',1)[0],str(previous),'exec'),ctx)
s = ctx['s']
s = s.replace('ckm_coeffs,td_coeffs,j_coeffs = [],[],[]','ckm_coeffs,td_coeffs,j_coeffs,triangle_coeffs = [],[],[],[]')
s = s.replace('    j_coeffs.append(', '''    ta,tb = up[:,0].imag,up[:,1].real
    triangle_coeffs.append([(ta[i]**2,tb[i]**2-ta[i]**2,2*ta[i]*tb[i],abs(up[i,2])**2) for i in range(3)])
    j_coeffs.append(''')
s = s.replace('orientation=0,contract=False','orientation=0,contract=False,angles=None')
s = s.replace('    return h,ratio_identity,ckm,td,jl,rejected', '''    # All first-column numerators use the same positive base.
    def intersect(a,b):
        return np.maximum(a[0],b[0]),np.minimum(a[1],b[1])

    def triangle(coeffs):
        u,c,v = [add(add(mul(point(c0,1e-12),base),mul(point(c1,1e-12),pnum)),
                    mul(point(c2,1e-12),xnum)) for c0,c1,c2,_ in coeffs]
        ub,cb,tb = [point(row[3],1e-12) for row in coeffs]
        u = intersect(u,mul(sub(sub(point(1),ub),target2),base))
        v = intersect(v,mul(mul(sub(point(1),tb),f),base))
        c = intersect(c,sub(sub(base,u),v))
        fail = (u[0]>u[1])|(v[0]>v[1])|(c[0]>c[1])
        A2,B2,C2 = [mul(tuple(np.maximum(0,i) for i in X),b) for X,b in [(u,ub),(c,cb),(v,tb)]]

        def relation(A2,B2,C2,j):
            if angles is None:
                alo = K['JOINT']['OBSERVED'][j]-2*K['JOINT']['ERROR_LOW'][j]
                ahi = K['JOINT']['OBSERVED'][j]+2*K['JOINT']['ERROR_HIGH'][j]
            else:
                alo,ahi = angles[j]-1e-9,angles[j]+1e-9
            cos = outward(np.cos(np.deg2rad(ahi))-1e-12,np.cos(np.deg2rad(alo))+1e-12)
            rad = mul(A2,C2)
            denom = mul(point(2),outward(np.sqrt(np.maximum(0,rad[0])),np.sqrt(np.maximum(0,rad[1]))))
            err = sub(sub(add(A2,C2),B2),mul(cos,denom))
            return (err[0]>0)|(err[1]<0)
        return fail|relation(A2,B2,C2,0)|relation(A2,C2,B2,1)

    return h,ratio_identity,ckm,td,jl,rejected,[triangle(c) for c in triangle_coeffs]''')
s = s.replace('def bound(op,P,two_rows,orientation,contract):','def bound(op,P,two_rows,orientation,contract,angle_gate=False):')
s = s.replace('h,d,ckm,td,jl,rejected = expressions','h,d,ckm,td,jl,rejected,bad_angle = expressions')
s = s.replace("        counts['contract']", '''        fail_a = np.logical_and.reduce([v|r|j|g for v,r,j,g in zip(bad_v,bad_td,bad_j,bad_angle)]) if angle_gate else np.zeros(len(boxes),bool)
        counts['triangle'] += int(sum(fail_a&~(fail_h|fail_d|fail_v|fail_t|fail_j|rejected)))
        counts['contract']''')
s = s.replace('boxes[~(fail_h|fail_d|fail_v|fail_t|fail_j|rejected)]','boxes[~(fail_h|fail_d|fail_v|fail_t|fail_j|rejected|fail_a)]')
s = s.replace('h,d,v,w,j,reject = expressions','h,d,v,w,j,reject,bad = expressions')
s = s.replace("q['orientation'],True)", "q['orientation'],True,actual['held_out_quark'][:2])")
s = s.replace("    assert not reject[0] and jj", "    assert not bad[list(product((1,-1),repeat=2)).index(tuple(q['signs']))][0]\n    assert not reject[0] and jj")
s = s.replace('baseline=bound(op,P,True,orientation,False),contracted=bound(op,P,True,orientation,True)',
              'baseline=bound(op,P,True,orientation,True),triangle=bound(op,P,True,orientation,True,True)')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
