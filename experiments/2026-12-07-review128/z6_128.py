import sys, time
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "2026-12-07-iter124"))
import content124 as c
TRI = {0: 0, 1: 1, 2: 2}
def z(S, s, mod):
    for t, k in S:
        col, d = c.TYPES[t]
        want = (3 * (d - 1) - 2 * TRI[col])
        if (s * k - want) % mod: return False
    return True
def quot(S):
    out = []
    for mod, name in ((6, "Z6"), (3, "Z3"), (2, "Z2")):
        if any(z(S, s, mod) for s in (1, -1)): out.append(name)
    return out
SM = tuple(sorted([(4, 1), (3, -4), (3, 2), (1, -3), (0, 6)])); SM = min(SM, tuple(sorted((t, -k) for t, k in SM)))
print("observed:", quot(SM))
t0 = time.time()
for n in (4, 5, 6):
    S = c.gen_sets(n)
    mh = [x for x in S if c.mass_h(x)]
    q6 = [x for x in S if "Z6" in quot(x)]
    both = [x for x in mh if "Z6" in quot(x)]
    acc = [x for x in both if c.accidental(x, c.mass_h(x)[0]) == 2]
    print(f"n={n}: sets {len(S)}; Z6-compatible {len(q6)}; Higgs mass for all {len(mh)}; both {len(both)}; both and 2 accidental U(1) {len(acc)}  ({time.time()-t0:.0f}s)")
    if n == 6:
        for x in both[:12]: print("   ", c.describe(x), "h=", c.mass_h(x))
