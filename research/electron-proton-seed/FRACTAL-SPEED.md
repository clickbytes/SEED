# A fractal dependence of speed on scale (trial model)

**Provenance.** Independent research note from the owner's working folder, written in Polish on 2026-12-07 and translated into English; see [`README.md`](README.md). Not a registered SEED result. External sources are cited as the note cites them.

State on 7 December 2026. "Scale of the field" can mean the energy or frequency of a probe, the value of a background field, or the renormalisation scale of a theory. These meanings lead to different observables. The equations below are trial models only.

## Mathematical construction

Let `x = ln(k/k*)`, where `k` is the dimensionless ratio of the scale studied to a reference scale and `k*` marks a special scale. The logarithm makes equal shifts of `x` correspond to equal multiplicative factors of scale. The simplest model that repeats in scale is `v(k)/c* = 1 + ε cos(ωx)`. It gives log-periodic oscillations and discrete scale invariance, but a single sinusoid is not a fractal.

An example hierarchy of ripples can be written as

`v(k)/c* = 1 − ε [ x²/(1+x²) + η Σ_{n=1}^∞ 2^{-n} (1−cos(3^n x))/2 ]`, with `ε > 0`, `η ≥ 0` and `ε` small enough.

Every term in the bracket is non-negative, so `v(k) ≤ c*`, and the maximum `v(k*) = c*` is forced by the construction. The first term selects one scale; the second builds structure on ever finer scales in the variable `ln k`. This is an illustration, not a derivation of a physical law and not evidence that the real speed has a fractal profile. One would still have to define a dispersion relation `ω(k)`, check whether `v = dω/dk` describes the measured group velocity, and keep causality and agreement with measurements.

Literature on log-periodic oscillations and discrete scale invariance: https://doi.org/10.1016/S0370-1573(97)00076-8.

## Three different meanings of speed

`v_phase = ω/k` is the phase velocity; `v_group = dω/dk` describes the motion of a narrow wave packet; the front velocity, or the limit of causal influence, needs an analysis of the whole theory. A group velocity that varies with frequency does not by itself mean a change of the maximum speed of information. If the hypothesis concerns a universal limiting speed, the space-time symmetry structure and the behaviour of all fields must be specified. If it concerns photons only, the first test is the dispersion of photons of different energies.

Source on phase and group velocity: https://ocw.mit.edu/courses/res-6-002-electromagnetic-field-theory-a-problem-solving-approach-spring-2008/a351c693a668be056fefd2ffff0dc068_MITRES_6_002S08_chp07_text.pdf.

## Which data touch the model

GW170817 limits the difference between the speed of a gravitational wave at detector frequencies and that of gamma-ray photons from one event. The conclusion rests on an assumption about the emission delay of the two signals. One event does not map the shape of a hypothetical function and does not constrain an arbitrary narrow feature at an unobserved scale.

Source: https://arxiv.org/abs/1710.05834.

Different photon energies from one gamma-ray burst test dispersion within the electromagnetic sector. Analyses of GRB 090510 constrain simple linear and quadratic corrections growing with energy. These limits are not automatically a constraint on every fractal shape; for a concrete function one has to compute the predicted arrival times of photons of the given energies and include the uncertainty of the emission time.

Sources: https://doi.org/10.1103/PhysRevD.87.122001 and https://www.nature.com/articles/nature08574.

## Relation to the seed

For this to be a single-seed hypothesis, the same parameter must fix `k*`, the amplitude and the frequencies of the hierarchy, or they must follow from a rule of the theory. If they are independent parameters fitted to data, the fractal alone does not reduce the number of unknowns. One must also show a mechanism by which the same rule predicts `alpha` and `m_e/m_p`; this does not follow algebraically from a speed function. Most decisive would be a formula for observable arrival-time differences, with a stated scale and amplitude, given in advance and checked on independent events.
