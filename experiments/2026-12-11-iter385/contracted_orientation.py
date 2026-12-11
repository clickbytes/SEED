"""Contract the down-ratio interval then enforce sign(J) in each surviving branch."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
previous = ROOT/'2026-12-11-iter380/two_ckm_rows.py'
ctx = {'__file__':str(previous)}
exec(compile(previous.read_text().rsplit('\nexec(compile',1)[0],str(previous),'exec'),ctx)
s = ctx['s']
s = s.replace('ckm_coeffs,td_coeffs = [],[]','ckm_coeffs,td_coeffs,j_coeffs = [],[],[]')
s = s.replace('    a,b = up[2,0].imag,up[2,1].real', '''    j_coeffs.append((up[1,2]*up[0,2].conjugate()).real*(a*up[1,1].real-b*up[1,0].imag))
    a,b = up[2,0].imag,up[2,1].real''')
s = s.replace('target=None,exact_rd=None,exact_R=None','target=None,exact_rd=None,exact_R=None,orientation=0,contract=False')
s = s.replace('    ratio_identity = sub(trd,', '''    rejected = np.zeros(len(boxes),bool)
    if contract:
        detd = mul(mul(y,z),detw)
        good = detd[0]>0
        safe = tuple(np.where(good,b,1.) for b in detd)
        T = div(trd,safe)
        valid = good&(T[1]>=2)
        T = tuple(np.where(valid,np.maximum(2,b),2.) for b in T)
        rad = sub(sq(T),point(4))
        radical = outward(np.sqrt(np.maximum(0,rad[0])),np.sqrt(np.maximum(0,rad[1])))
        implied = div(point(2),add(T,radical))
        rd2 = np.maximum(rd[0],implied[0]),np.minimum(rd[1],implied[1])
        rejected = (valid&(rd2[0]>rd2[1]))|(good&~valid)
        rd = tuple(np.where(valid&~rejected,b,a) for a,b in zip(rd,rd2))
    ratio_identity = sub(trd,''')
s = s.replace('    return h,ratio_identity,ckm,td', '''    H12re = mul(z,add(mul(y,mul(wr,trw)),add(sq(w22),om)))
    jl = [mul(point(orientation*c,1e-12),H12re) for c in j_coeffs]
    return h,ratio_identity,ckm,td,jl,rejected''')
s = s.replace('def bound(op,P,two_rows):','def bound(op,P,two_rows,orientation,contract):')
s = s.replace('h,d,ckm,td = expressions(boxes,op,P)','h,d,ckm,td,jl,rejected = expressions(boxes,op,P,orientation=orientation,contract=contract)')
s = s.replace('        counts[\'td_row\']', '''        bad_j = [f[1]<=0 for f in jl]
        fail_j = np.logical_and.reduce([v|r|j for v,r,j in zip(bad_v,bad_td,bad_j)]) if contract else np.zeros(len(boxes),bool)
        counts['contract'] += int(sum(rejected))
        counts['J_orientation'] += int(sum(fail_j&~(fail_h|fail_d|fail_v|fail_t|rejected)))
        counts['td_row']''')
s = s.replace('boxes[~(fail_h|fail_d|fail_v|fail_t)]','boxes[~(fail_h|fail_d|fail_v|fail_t|fail_j|rejected)]')
s = s.replace("h,d,v,w = expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'],actual['down_mass_ratio'],actual['held_out_quark'][2])",
              "h,d,v,w,j,reject = expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'],actual['down_mass_ratio'],actual['held_out_quark'][2],q['orientation'],True)")
s = s.replace('    assert ww[0][0]<=0<=ww[1][0], ww', '''    assert ww[0][0]<=0<=ww[1][0], ww
    jj = j[list(product((1,-1),repeat=2)).index(tuple(q['signs']))]
    assert not reject[0] and jj[0][0]>0, (q['signs'],q['orientation'],jj)''')
s = s.replace("2026-12-11-iter370/output-operator-intervals.txt", "2026-12-11-iter380/output-two-ckm-rows.txt")
s = s.replace("if q['unresolved']", "if q['two_rows']['unresolved']").replace('assert len(remain)==22','assert len(remain)==15')
s = s.replace('baseline=bound(op,P,False),two_rows=bound(op,P,True)',
              'baseline=bound(op,P,True,orientation,False),contracted=bound(op,P,True,orientation,True)')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
