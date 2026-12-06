"""Owner's side question (iteration 112): is there a constant that marks the mass where a black hole becomes a quasar?
Mass scales built from CODATA constants; the solar mass is the IAU value GM_sun / G."""
import math
G=6.67430e-11; c=299792458.0; mp=1.67262192369e-27; sT=6.6524587321e-29; hbar=1.054571817e-34
GMsun=1.32712440018e20; Msun=GMsun/G; Rsun=6.957e8
LEdd_sun=4*math.pi*G*Msun*mp*c/sT
print(f"M_sun = {Msun:.4e} kg;  L_Edd per solar mass = {LEdd_sun:.3e} W = {LEdd_sun*1e7:.3e} erg/s")
for eps in (0.057,0.1,0.3):
    t=eps/(1-eps)*sT*c/(4*math.pi*G*mp); print(f"  e-fold growth time (eps={eps}): {t/3.156e7/1e6:.1f} Myr (independent of the mass)")
mP=math.sqrt(hbar*c/G); print(f"Planck mass {mP:.3e} kg; m_P^3/m_p^2 = {mP**3/mp**2:.3e} kg = {mP**3/mp**2/Msun:.2f} Msun (Chandrasekhar scale; the true limit is about 1.4)")
Mh=(Rsun*c**2/(2*G))**1.5/math.sqrt(Msun)
print(f"Hills mass for a Sun-like star (tidal radius equals the horizon): {Mh/Msun:.2e} Msun (depends on the star's density, so not a constant)")
for M in (1e6,1e8,1e10): print(f"  M={M:.0e} Msun: L_Edd = {LEdd_sun*M:.2e} W; r_s = {2*G*M*Msun/c**2/1.496e11:.2f} AU")
