# Iteration 116 report (2026-12-07): one node for two holes?

Plan: [`iter-116.md`](iter-116.md) (counting rule, formulas and the economy gate written before the run). Script and output: `experiments/2026-12-07-iter116/axion116.py`, `output-iter116.txt`. Probe 149. Inputs typed from memory are flagged below.

## A. The count corrected

28 continuous inputs (iteration 106) plus the five cosmological ones that were not listed (Omega_b h^2, Omega_c h^2, tau, A_s, n_s; the cosmological term was already counted) give **33 continuous inputs** for the particle-physics plus flat-cosmology description. The synthesis and iteration 106 should be read with 33 where they say 28 and mean "everything free"; the 28 remains the particle-physics-plus-gravity part. The discrete inputs (N_c odd, generations, dimension of space) stay a separate list ([iteration 115](iter-115-report.md)). The baryon asymmetry is the same number as Omega_b h^2, not a sixth.

## B. What the axion proposal needs (memory formulas, approximate, no gate)

| initial angle theta_i | f_a needed for Omega_a h^2 = 0.1200 | axion mass | position between 246 GeV (0) and the Planck mass (1) |
|---|---|---|---|
| 1 | 9.0e11 GeV | 6.3 micro-eV | 0.57 |
| pi / sqrt(3) (rms of a uniform angle) | 3.3e11 GeV | 17.5 micro-eV | 0.55 |
| 0.1 | 4.6e13 GeV | 0.12 micro-eV | 0.68 |

The geometric mean of the electroweak scale and the Planck mass is 5.5e10 GeV; the needed f_a sits within a factor of 2 to 8 of the middle of the logarithmic range for generic angles. That is a remark about scale, not a test (the needed f_a depends on the remembered relic formula). With m_a f_a = (75.5 MeV)^2 (memory) the check value m_a = 5.70 micro-eV at f_a = 1e12 GeV reproduces the remembered number.

**Bookkeeping:** the axion removes theta_QCD and Omega_c h^2 as free inputs and adds f_a and theta_i: net 0 (33 stays 33), or -1 if theta_i is fixed by an argument rather than being an input. So the axion is the only candidate that closes two holes with the same number of free numbers it removes; it does not shorten the list, it explains two entries of it with two others.

## C. Economy of common-cause candidates (counts from memory)

| candidate | holes | inputs removed | inputs added | net | economy |
|---|---|---|---|---|---|
| axion | theta_QCD, dark matter | 2 | 2 | 0 | no |
| supersymmetry at 1-3 TeV | unification, hierarchy, a dark-matter candidate | 0 | about 105 | +105 | no |
| seesaw with three heavy neutrinos | neutrino masses | 0 | 3 | +3 | no |
| SU(5)-type unification | three gauge couplings, charge quantisation | 2 | 1 | -1 | **yes (on paper)** |

**Gate (economy), registered expectation: no candidate is a strict economy. Result: not met as written**, because the SU(5)-type count (two couplings removed, one scale added) gives -1. Three limits take most of its weight: (i) the count omits the parameters of the extra Higgs sector such a group needs (memory), (ii) the Standard-Model couplings do not meet (77 sigma, [iteration 104](iter-104-report.md)), so the unification the economy relies on fails without further states, and (iii) the minimal version is excluded by the proton-decay bound (memory). Supersymmetry closes the unification by [iteration 104](iter-104-report.md) at +105 parameters (memory). So **the one economy on paper is contradicted by a computation in this repository, and the one version that unifies the couplings is the most expensive.**

## Reading

- The synthesis's candidate 6 (does one node close more than one non-closure) now has a bookkeeping answer: the axion does, at zero net change in the count; none of the candidates reduces the count in a way that survives the checks.
- The pattern across the table is that explanation costs inputs: the proposals that remove the most coincidences add the most parameters, except the axion, which is neutral.
- The counts in part C are from memory and flagged; part B's numbers are approximate. Nothing here says the axion exists.

## Limits

The count of 33 counts free numbers of the standard description, not independent facts; removed and added numbers of part C are from memory; part B uses remembered formulas; "closing a hole" is defined by the plan's bookkeeping, not by a measurement.
