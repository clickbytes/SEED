from __future__ import annotations
from seed import feynman

ODD = {"time", "vel", "mom", "angmom", "curr", "B", "vecpot", "magmom", "jdens"}
EVEN = {"mass", "len", "acc", "force", "energy", "charge", "E", "pot", "press", "edens", "temp"}

def rule(cls):
    v = dict(zip(feynman.BASES, feynman.dim(cls)))
    return int((v["T"] + v["I"]) % 2) if True else 0

ok = bad = 0
for c in sorted(ODD | EVEN):
    exp = 1 if c in ODD else 0
    got = rule(c)
    ok += got == exp; bad += got != exp
    print(f"{c:8s} expected {'odd ' if exp else 'even'} rule {'odd ' if got else 'even'}" + ("" if got == exp else "   <-- differs"))
print(f"rule reproduces {ok} of {ok + bad} known T-parities")
