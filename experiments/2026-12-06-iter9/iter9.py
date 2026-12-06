"""Iteration 9: numerology meter on all dimensionless CODATA ratios."""
from __future__ import annotations

from seed import codata, meter

rows = codata.parse(codata.DEFAULT_PATH)
cand = {}
for name, r in rows.items():
    if r.unit.strip() not in ("1", "") or r.exact:
        continue
    if "ratio" not in name.lower() and "fine-structure" not in name.lower():
        continue
    v = r.value
    if v <= 0:
        continue
    v = v if v >= 1 else 1 / v
    if not (1.2 <= v <= 5000):
        continue
    cand[name] = (v, r.relative_uncertainty)
# de-duplicate numerically equal values
uniq, seen = {}, []
for name, (v, u) in sorted(cand.items(), key=lambda kv: kv[1][1]):
    if any(abs(v - w) / w < 1e-6 for w in seen):
        continue
    seen.append(v)
    uniq[name] = (v, u)
print(f"{len(cand)} dimensionless ratios in [1.2, 5000]; {len(uniq)} after removing numerical duplicates")
levels = meter.enumerate_levels([v for v, _ in uniq.values()], 4)
print("levels:", {k: len(x) for k, x in levels.items()})
print(f"\n{'ratio':<48}{'value':>14}{'rel.unc':>10}{'p_corr':>9}  best formula (size, rel.err)")
precise = hits = 0
sig = []
for name, (v, u) in uniq.items():
    cal = meter.calibrate(v, u, levels, n_null=1000)
    best = min(cal.sizes, key=lambda s: s.rel_error) if hasattr(cal.sizes[0], "rel_error") else cal.sizes[-1]
    form = cal.closest[0] if cal.closest else ("", 0, 0)
    flag = "  <--" if cal.corrected_p < 0.05 else ""
    if u <= 1e-6:
        precise += 1
        hits += cal.corrected_p < 0.05
    print(f"{name[:47]:<48}{v:>14.6f}{u:>10.1e}{cal.corrected_p:>9.3f}  {form[0]} ({form[2]:.1e}; {form[2] / u:.0e} sigma){flag}")
    sig.append(form[2] / u)
print(f"\ntargets with relative uncertainty <= 1e-6: {precise}; corrected p < 0.05 among them: {hits} ({hits / max(precise, 1):.0%}); expected by chance about 5%")

print(f"closest formula per target, error in units of the measurement uncertainty: min {min(sig):.0e}, median {sorted(sig)[len(sig)//2]:.0e}; targets matched within 3 sigma: {sum(x < 3 for x in sig)}")
