"""A paired same-budget interval comparison in the reduced charged chart."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
reducer = ROOT/'2026-12-11-iter378/eliminated_chart.py'
ctx = {'__file__':str(reducer)}
exec(compile(reducer.read_text().split('\nexec(compile')[0],str(reducer),'exec'),ctx)
s = ctx['s']
s = s.replace('ckm_coeffs = []','ckm_coeffs,td_coeffs = [],[]')
s = s.replace('    ckm_coeffs.append((b*b,a*a-b*b,-2*a*b))', '''    ckm_coeffs.append((b*b,a*a-b*b,-2*a*b))
    a,b = up[2,0].imag,up[2,1].real
    td_coeffs.append((a*a,b*b-a*a,2*a*b,a*a+b*b))''')
s = s.replace('target=None,exact_rd=None','target=None,exact_rd=None,exact_R=None')
s = s.replace('    return h,ratio_identity,ckm', '''    R = (B['C']['LOW'][1]-1e-12,B['C']['HIGH'][1]+1e-12) if exact_R is None else point(exact_R,1e-12)
    rr = sq(R)
    f = div(rr,add(point(1),rr))
    td = [add(add(mul(sub(point(c0,1e-12),mul(point(total,1e-12),f)),base),mul(point(c1,1e-12),pnum)),
              mul(point(c2,1e-12),xnum)) for c0,c1,c2,total in td_coeffs]
    return h,ratio_identity,ckm,td''')
s = s.replace('def bound(op,P):','def bound(op,P,two_rows):')
s = s.replace('h,d,ckm = expressions(boxes,op,P)','h,d,ckm,td = expressions(boxes,op,P)')
s = s.replace('        fail_v = np.logical_and.reduce([(f[0]>0)|(f[1]<0) for f in ckm])', '''        bad_v = [(f[0]>0)|(f[1]<0) for f in ckm]
        bad_td = [(f[0]>0)|(f[1]<0) for f in td]
        fail_v = np.logical_and.reduce(bad_v)
        fail_t = np.logical_and.reduce([v|r for v,r in zip(bad_v,bad_td)]) if two_rows else np.zeros(len(boxes),bool)
        counts['td_row'] += int(sum(fail_t&~(fail_h|fail_d|fail_v)))''')
s = s.replace('boxes[~(fail_h|fail_d|fail_v)]','boxes[~(fail_h|fail_d|fail_v|fail_t)]')
s = s.replace("h,d,v = expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'],actual['down_mass_ratio'])",
              "h,d,v,w = expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'],actual['down_mass_ratio'],actual['held_out_quark'][2])")
s = s.replace('    assert vv[0][0]<=0<=vv[1][0], vv', '''    assert vv[0][0]<=0<=vv[1][0], vv
    ww = w[list(product((1,-1),repeat=2)).index(tuple(q['signs']))]
    assert ww[0][0]<=0<=ww[1][0], ww''')
s = s.replace('res = []\nfor a, op, orientation', '''previous = json.loads((ROOT/'2026-12-11-iter370/output-operator-intervals.txt').read_text(encoding='utf-8-sig'))
remain = sorted({tuple(q['operator']) for q in previous['results'] if q['unresolved']})
assert len(remain)==22
res = []
for a, op, orientation''')
s = s.replace('product(range(2),[(4.5,3,2/3),(3,4.5,1/6)],(1,-1))','product(range(2),remain,(1,-1))')
s = s.replace('**bound(op,P)','baseline=bound(op,P,False),two_rows=bound(op,P,True)')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
