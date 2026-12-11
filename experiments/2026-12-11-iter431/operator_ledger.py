from fractions import Fraction
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]


def read(i,name):
    p=root/f"2026-12-11-iter{i}"/name
    return json.loads(p.read_text(encoding="utf-8-sig"))


def op(x):
    return tuple(str(Fraction(v).limit_denominator(24)) for v in x)


def key(r):
    return op(r["operator"]),r["alignment"],r["orientation"]


base=read(370,"output-operator-intervals.txt")
keys={key(r) for r in base["results"]}
assert len(keys)==len(base["results"])==116
operators=sorted({k[0] for k in keys})
assert len(operators)==29 and all(sum(k[0]==o for k in keys)==4 for o in operators)
stages=[
    (370,base,lambda r:r["unresolved"]),
    (380,read(380,"output-two-ckm-rows.txt"),lambda r:r["two_rows"]["unresolved"]),
    (401,read(401,"output-centered-catalogue.txt"),lambda r:r["centered"]["unresolved"]),
    (403,read(403,"output-restart-cover.txt"),lambda r:r["levels"][-1]["unresolved"]),
    (418,read(418,"output-remaining-restarts.txt"),lambda r:r["levels"][-1]["unresolved"]),
    (420,read(420,"output-resumed-covers.txt"),lambda r:len(r["cover"]["codes"])),
]
reason={}
for i,data,count in stages:
    seen=set()
    for r in data["results"]:
        q=key(r)
        assert q in keys and q not in seen
        seen.add(q)
        assert count(r)>=0
        if count(r)==0:
            reason.setdefault(q,i)
latest=stages[-1][1]
prior={key(q):(d,q) for _,d,_ in stages[3:5] for q in d["results"]}
for row in latest["results"]:
    earlier,q=prior[key(row)]
    assert latest["root"]==earlier["root"] and latest["schedule"]==earlier["schedule"]
    codes=q["covers"]["17"]["codes"]
    assert len(codes)==len(set(codes)) and all(0<=c<2**17 for c in codes)
    assert row["steps"][0]["unresolved"]==len(codes)
    for a,b in zip(row["steps"][:-1],row["steps"][1:]):
        assert b["depth"]==a["depth"]+1 and b["tested"]==2*a["unresolved"]
        assert 0<=b["unresolved"]<=b["tested"]
    assert row["steps"][-1]["unresolved"]==len(row["cover"]["codes"])==0
viable={k[0] for k in keys-reason.keys()}
assert viable=={("3","9/2","1/6")} and len(reason)==112
cases=read(317,"output-splittings.txt")
for alignment in (102,120):
    assert any(q.get("verified") and q["alignment"]==alignment and op(q["operator"]) in viable
               for r in cases for q in r["trials"])
ledger={str(o):dict(closed={f"{a}/{s}":reason.get((o,a,s))
                            for _,a,s in sorted(k for k in keys if k[0]==o)}) for o in operators}
print(json.dumps(dict(charts=len(keys),closed_charts=len(reason),viable=list(viable),ledger=ledger),indent=2))
