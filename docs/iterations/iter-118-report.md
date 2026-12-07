# Iteration 118 report (2026-12-07): are the mysterious numbers the relevant ones?

Plan: [`iter-118.md`](iter-118.md) (classes, smallness measure, gate and the part-C question written before the ranking was run). Script and output: `experiments/2026-12-07-iter118/operators118.py`, `output-iter118.txt`. Probe 151. Values typed from memory (CKM and PMNS angles, A_s, tau, n_s, the neutrino mass placeholder, the theta_QCD bound) are flagged in the script; only their decade matters.

## Results

The 33 free inputs (28 + 5 of [iteration 116](iter-116-report.md); the Higgs-sector pair v and m_H is represented as mu^2 and the quartic, the same two numbers) with their smallness in decades relative to their natural unit:

| rank | smallness | class | number |
|---|---|---|---|
| 1 | 123.0 | relevant | cosmological term over the Planck mass to the fourth |
| 2 | 38.2 | irrelevant (G) | (m_p / M_Planck)^2, the weakness of gravity |
| 3 | 34.0 | relevant | Higgs mu^2 over the Planck mass squared |
| 4-6 | 12.7 | neutrino | m_nu / v with 0.05 eV (placeholder) |
| 7 | 10.0 | marginal | theta_QCD (a lower bound from the neutron dipole) |
| 8 | 8.7 | initial condition | A_s |
| 9 | 5.5 | marginal | electron Yukawa |
| 10 and below | at most 4.9 | marginal | the other Yukawas, gauge couplings, mixing angles |

**Gate D (registered):** the two relevant parameters occupy the top two places of the main ranking (without G): ranks 1 and 2, exact p = 0.0020 (the minimum possible with 32 items). Without neutrino masses p = 0.0025. With G in the pool they are ranks 1 and 3 (p = 0.0038 and 0.0046). **Gate met in all four readings.** Among the marginal parameters the largest smallness is 10 decades (theta_QCD, a bound), and among the charged fermions 5.5 decades (electron).

## Part C: a 38-decade hierarchy from a number of order 50

One-loop running from alpha_s(M_Z) = 0.118 with 5 and 6 flavours gives alpha_s^-1(M_Planck) = 52.5 (alpha_s = 0.019). The one-loop scale where the coupling diverges is 0.088 GeV (the two-loop value is about 0.2 GeV, memory), and ln(M_Planck / Lambda_QCD) = 46.4, so (Lambda / M_Planck)^2 = 10^-40.3 against the proton's 10^-38.2. The weakness of gravity as seen from the proton mass is therefore produced by a coupling whose inverse is about 50 through an exponential, not by a cancellation: **the second-ranked smallness is explained by a marginal parameter of ordinary size.** A 1% change in alpha_s^-1 at the Planck scale changes Lambda_QCD by a factor 1.6, so the hierarchy is sensitive to that number, but sensitive in the logarithmic way iteration 104 measured for alpha, not in the additive way of the other two. The Higgs term and the cosmological term receive additive contributions at each scale (memory), which is why their smallness reads as a cancellation.

## Reading

- **The hypothesis of the synthesis (section 5) is supported by the registered gate:** the numbers with the most extreme smallness are the two with positive mass dimension. The mysterious numbers are the relevant ones, and the third (gravity's weakness) is not a separate mystery but follows from an O(50) marginal coupling.
- **A caution on the gate:** the measure compares a dimensionful parameter with the Planck scale and a dimensionless one with 1, which already tends to put dimensionful parameters on top. The informative content is that no marginal parameter exceeds 10 decades (and the charged ones 5.5), while the two relevant ones are at 34 and 123; and that the one non-relevant extreme (G) is accounted for by the running coupling.
- **Theta_QCD is the marginal outlier** (at least 10 decades), consistent with the lead that periodic parameters are special (the axion is the proposal for it, iteration 116). It is a bound, so the true smallness may be larger.
- **The neutrino masses are the open case:** if they are Dirac Yukawas they are marginal parameters at 12.7 decades, the largest marginal smallness and above theta_QCD; if Majorana (dimension-5 operator suppressed by a heavy scale, memory) they are irrelevant parameters whose smallness is natural for a heavy scale near 1e14 GeV. The ranking holds either way (the relevant numbers are 1 and 2 in both).
- **Status:** a supported hypothesis in this registered form, resting on memory values of decades and on a measure that favours dimensionful parameters; not a finding in the sense of `findings/` (it is analytic bookkeeping, not a test against data with a null). It adds a hierarchy of the 33 inputs: two relevant parameters that need additive cancellation; one periodic parameter; flavour hierarchies within 5.5 decades (charged) that exponentials of order-10 numbers can produce (Froggatt-Nielsen style, memory); the rest of order one.

## Limits

Smallness in decades is not tuning; the measure and the natural units are my choices; the classes of the neutrino masses depend on an unknown; the values from memory matter only in their decade; the Planck mass is used as the natural scale, which is itself an assumption about where new physics sits.
