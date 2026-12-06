"""Iteration 106: count of independent inputs; the Cabibbo relation; summary of closure."""
from __future__ import annotations
import math
from seed import ledger
L = ledger.build()
I = L.with_status(ledger.Status.INDEPENDENT)
sm = [n for n in I if "sm" in n.tags]; out = [n for n in I if "outside_sm" in n.tags]
conv = L.with_status(ledger.Status.CONVENTIONAL); der = L.with_status(ledger.Status.DERIVED)
print(f"inputs in established physics: {len(sm)} Standard Model + {len(out)} outside ({', '.join(n.name for n in out)}) = {len(sm) + len(out)}")
dimful = [n.name for n in sm + out if n.unit in ("MeV", "GeV", "eV") or n.name in ("G", "Lambda_cosmo")]
print(f"dimensionful among them: {len(dimful)} -> pure numbers after choosing one mass (e.g. the Planck mass) as the unit: {len(sm) + len(out) - 1}")
print(f"conventional (fixed by SI): {len(conv)}; derived nodes: {len(der)}")
by = {}
for n in der: by.setdefault(n.link.value if n.link else "none", []).append(n.name)
for k, v in by.items(): print(f"   derived by {k}: {len(v)}")
props = [n for n in L if n.proposed_parents]
print(f"\nproposed relations: {len(props)} -> inputs if all held: {len(sm) + len(out) - len(props)}")
for n in props: print(f"   {n.name:12s} from {', '.join(n.proposed_parents)}: {n.proposed_note}")
# Cabibbo (Gatto-Sartori-Tonin) with the ledger's orientation values
md, ms, th = L["m_d"].value, L["m_s"].value, L["theta12_CKM"].value
r = math.sqrt(md / ms); s12 = math.sin(math.radians(th))
unc = 0.5 * math.hypot(L["m_d"].rel_uncertainty, L["m_s"].rel_uncertainty)
print(f"\nCabibbo: sqrt(m_d/m_s) = {r:.4f}, sin(theta_12) = {s12:.4f}; difference {r / s12 - 1:+.1%}; relative uncertainty of sqrt(m_d/m_s) from the ledger's orientation values {unc:.1%} -> {abs(r / s12 - 1) / unc:.1f} sigma")
