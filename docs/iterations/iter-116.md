# Iteration 116 plan (2026-12-07): one node for two holes? Recount with cosmology, and the bookkeeping of common-cause candidates

Graph node D of the owner's step graph: could one new quantity (the axion) close both the smallness of theta_QCD and the dark-matter abundance? The synthesis (candidate 6) asks the question as "does any single added node close more than one non-closure". This iteration makes the question measurable by bookkeeping, and corrects a gap in the count of iteration 106.

## A. Recount of the independent inputs including cosmology

The count of 28 (iteration 106) lists particle-physics inputs plus G and the cosmological term. The base flat LambdaCDM description has six parameters: Omega_b h^2, Omega_c h^2, the acoustic angular scale (equivalently H0), tau, ln(10^10 A_s) and n_s [memory of the standard six; the values of two are in `data/cosmology/values.md`]. The cosmological term already counts as one of them (through the acoustic scale and flatness). So the cosmological inputs not yet counted are Omega_b h^2, Omega_c h^2, tau, A_s, n_s: five. Registered result: 28 + 5 = 33 continuous inputs for the particle-physics plus flat-cosmology description, and the baryon asymmetry is not a sixth (it is the same number as Omega_b h^2).

## B. Axion bookkeeping and the number it needs

- Inputs removed: theta_QCD (becomes dynamical); Omega_c h^2 (becomes computed). Inputs added: the decay constant f_a and the initial misalignment angle theta_i. Net count change registered: **0** (33 stays 33), unless theta_i is not an input (an anthropic or inflationary argument), in which case -1.
- The numbers: m_a f_a = sqrt(chi), with the topological susceptibility chi^(1/4) = 75.5 MeV [memory]; the relic density by misalignment, Omega_a h^2 = 0.12 theta_i^2 (f_a / 9e11 GeV)^1.17 [memory, approximate]. Solve for f_a at theta_i = 1 and at theta_i = pi / sqrt(3) (the rms of a uniform angle in (-pi, pi)), and report m_a. Where the f_a lies on a log scale between the electroweak scale (246 GeV) and the Planck mass.
- **No gate on these numbers** (they depend on remembered inputs); they show the order of magnitude of what the proposal needs, flagged.

## C. Economy table of common-cause candidates

Candidates: the axion; supersymmetry at 1-3 TeV (iteration 104: it closes unification); a seesaw with three heavy neutrinos; a grand unified group (SU(5), from memory: one coupling instead of three). For each: which holes it addresses (theta_QCD, dark matter, unification, neutrino masses, charge quantisation), the number of inputs it removes and the number it adds, from memory and flagged.
**Gate (economy):** a candidate is an economy only if the inputs removed exceed those added. Expectation written now: no candidate is a strict economy by this count; the axion is neutral (0), supersymmetry costs the most (a large number of added parameters, from memory about 105), and the benefit of each is explanatory (a coincidence explained) rather than a smaller count.

## Limits written now

The count of 33 is a count of inputs that are free in the standard description, not of independent facts of nature; the removal and addition counts of part C are from memory; the axion formulas are approximate; "closing a hole" is not a measurement. No claim about which theory is true.
