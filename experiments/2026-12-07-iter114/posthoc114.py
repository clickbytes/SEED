"""Post hoc checks of iteration 114 (added after seeing the first run; labelled so in the report)."""
import bisect, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from seed import meter
from fractions import Fraction
# 1. Omega_Lambda / Omega_m from a 3-decimal Omega_m is an exact fraction
t = (1 - 0.315) / 0.315
print("1. (1 - 0.315)/0.315 =", Fraction(685, 315).limit_denominator(1000), f"= {t:.10f}")
xs = [k / 1000 for k in range(290, 341)]            # Omega_m written with three decimals, 0.290 to 0.340
targets = [(1 - x) / x for x in xs]
levels = meter.enumerate_levels(targets, max_leaves=4)
pool = sorted(v for k in levels for v, _ in levels[k])
def best_err(y):
    i = bisect.bisect_left(pool, y); return min(abs(pool[j] - y) / y for j in (i - 1, i) if 0 <= j < len(pool))
errs = [best_err(y) for y in targets]
real = best_err(t)
share = sum(e <= max(real, 1e-12) for e in errs) / len(errs)
exact = sum(e < 1e-9 for e in errs)
print(f"   rounding-matched null: Omega_m = 0.290..0.340 in steps of 0.001 ({len(xs)} values): exact 4-leaf match in {exact} of {len(xs)}; share matched at least as well as 0.315: {share:.2f}")
# 2. hydrogen threshold with the memory split forced to the measured m_n - m_p
me, dm = 0.51099895, 1.29333236
for qcd, em, label in ((2.52, -1.00, "memory split (sums to 1.52)"), (2.52, dm - 2.52, "QCD part kept, EM rescaled"), (dm + 1.00, -1.00, "EM part kept, QCD rescaled")):
    print(f"2. {label:30s}: QCD {qcd:.3f}, EM {em:.3f} MeV -> hydrogen unstable at alpha x {(qcd - me) / -em:.2f}")
