"""Iteration 116, as registered in docs/iterations/iter-116.md. Inputs typed from memory are labelled."""
import math
print("== A. recount ==")
particle_and_G_and_Lambda = 28
extra_cosmology = ["Omega_b h^2", "Omega_c h^2", "tau", "A_s", "n_s"]
print(f"  28 + {len(extra_cosmology)} ({', '.join(extra_cosmology)}) = {28 + len(extra_cosmology)} continuous inputs (Lambda already counted)")
print("\n== B. axion numbers (memory: chi^(1/4) = 75.5 MeV; Omega_a h^2 = 0.12 theta_i^2 (f_a / 9e11 GeV)^1.17) ==")
chi14 = 75.5e6                                    # eV
maf = chi14 ** 2                                  # m_a f_a in eV^2
def m_a_ueV(f_a_GeV): return maf / (f_a_GeV * 1e9) * 1e6
Oc = 0.1200                                       # Planck 2018, data/cosmology/values.md
vew, MPl = 246.22, 1.2209e19
for label, th in (("theta_i = 1", 1.0), ("theta_i = pi/sqrt(3) (uniform rms)", math.pi / math.sqrt(3)), ("theta_i = 0.1", 0.1)):
    fa = 9e11 * (Oc / (0.12 * th ** 2)) ** (1 / 1.17)
    pos = (math.log10(fa) - math.log10(vew)) / (math.log10(MPl) - math.log10(vew))
    print(f"  {label:36s}: f_a = {fa:.2e} GeV, m_a = {m_a_ueV(fa):.2f} micro-eV, position on the log scale from 246 GeV (0) to M_Planck (1): {pos:.2f}")
print(f"  geometric mean of 246 GeV and M_Planck: {math.sqrt(vew*MPl):.2e} GeV (for scale only)")
print(f"  m_a for f_a = 1e12 GeV: {m_a_ueV(1e12):.2f} micro-eV (known value about 5.7, memory)")
print("\n== C. economy table (counts from memory) ==")
table = [
 # name, holes addressed, removed, added, note
 ("axion", "theta_QCD, dark matter", 2, 2, "removes theta_QCD, Omega_c h^2; adds f_a, theta_i (net 0; -1 if theta_i is not an input)"),
 ("supersymmetry (MSSM) at 1-3 TeV", "unification (iteration 104), hierarchy, a dark-matter candidate", 0, 105, "adds about 105 parameters (memory); explains one coincidence of the 28"),
 ("seesaw, 3 heavy neutrinos", "neutrino masses", 0, 3, "adds three heavy masses (memory); trades 3 light masses for 3 heavy plus mixing"),
 ("SU(5)-type unification", "three gauge couplings to one, charge quantisation", 2, 1, "removes two couplings, adds the unification scale (memory); proton decay limits it"),
]
for name, holes, rem, add, note in table:
    print(f"  {name:34s} removed {rem:3d}  added {add:3d}  net {add - rem:+4d}  economy: {'yes' if rem > add else 'no'}  [{holes}]")
print("  GATE (economy): any candidate with removed > added:", [n for n, _, r, a, _ in table if r > a] or "none")
