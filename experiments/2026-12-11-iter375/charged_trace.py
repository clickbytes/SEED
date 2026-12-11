"""Extend 370 by the original heavy-cap bound on charged conditioning."""
from pathlib import Path

base = Path(__file__).resolve().parents[1] / '2026-12-11-iter370/operator_intervals.py'
s = base.read_text()
s = s.replace('    return h,ratio_identity,ckm', '''    T0 = add(add(div(Y,Z),div(Z,Y)),div(sq(x),mul(Y,Z)))
    K = div(Q,rd)
    root5 = point(np.sqrt(5),1e-15)
    small,large = div(K,root5),mul(K,root5)
    assert np.all(small[0]>1)
    # g(u)=u+1/u is increasing at u>1. Lower and upper are outward.
    lo = add(small,div(point(1),small))[0]
    hi = add(large,div(point(1),large))[1]
    fail_q = (T0[1]<lo)|(T0[0]>hi)
    return h,ratio_identity,ckm,fail_q''')
s = s.replace('h,d,ckm = expressions(boxes,op,P)','h,d,ckm,fail_q = expressions(boxes,op,P)')
s = s.replace("counts['heavy'] += int(sum(fail_h))", "counts['charged_trace'] += int(sum(fail_q))\n        counts['heavy'] += int(sum(fail_h&~fail_q))")
s = s.replace('fail_d&~fail_h','fail_d&~(fail_h|fail_q)').replace('fail_v&~(fail_h|fail_d)','fail_v&~(fail_h|fail_d|fail_q)')
s = s.replace('boxes[~(fail_h|fail_d|fail_v)]','boxes[~(fail_h|fail_d|fail_v|fail_q)]')
s = s.replace('h,d,v = expressions','h,d,v,reject_q = expressions').replace("    vv = v[list", "    assert not reject_q[0]\n    vv = v[list")
s = s.replace('res = []\nfor a, op, orientation', '''previous = json.loads((ROOT/'2026-12-11-iter370/output-operator-intervals.txt').read_text(encoding='utf-8-sig'))
remain = {tuple(q['operator']) for q in previous['results'] if q['unresolved']}
assert len(remain)==22
res = []
for a, op, orientation''').replace("product(range(2),A['catalogue'],(1,-1))", "product(range(2),sorted(remain),(1,-1))")
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
