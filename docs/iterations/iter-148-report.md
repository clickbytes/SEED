# Iteration 148 report (2026-12-07): candidate numbers by field and energy scale

Plan: [`iter-148.md`](iter-148.md), committed before the counts (commit 7265cc4). Script and output: `experiments/2026-12-07-iter148/fields148.py`, `output-fields148.txt`. Figure: `docs/figures/candidates-by-scale.svg`. Probe 188. Result page: [`../candidates-by-scale.md`](../candidates-by-scale.md).

## Counts (inputs that matter, per field)

Electroweak and top 5; flavour and τ 11; hadrons and muon 8; nuclear 11; stars 6; atoms and chemistry 5; neutrinos 7; cosmology 14 (6 own, 8 through the proton-mass unit); molecules and hyperfine 5; Planck scale 0. All 32 inputs are felt by at least one field.

## What shows (described, not tested)

- **A shared core of five inputs** (α, y_e, sin²θ_W, α_s, v/M_Pl) is felt by 5 to 8 fields each; **21 of 32 inputs are felt by one field only**. The world from molecules to stars needs the core plus the light quark masses (11 inputs for nuclear, stars, atoms and molecules together; 5 for atoms and chemistry alone).
- **The count is not monotonic in energy**: it peaks at the nuclear scale and in flavour (11 each), not at the highest energy.
- **The desert**: no measured physics in 17 of the 34 decades between the lowest field and the Planck scale.
- **Macroscopic masses are powers of m_p in Planck units** (Tegmark et al. table 2), and m_p comes from α_s by transmutation (iteration 118).

All four are stated in the literature (table on the result page); none is new here. The step gives the owner a map of where a test would pay: a relation for one of the five core inputs would be felt by every field below the nucleus, and the four candidates known for them are listed with their status. Nothing was run on them.

## Deviation from the plan

The plan listed the smallness of iteration 118 as a column of the catalogue. Iteration 118 prints only the twelve smallest inputs; the column was dropped rather than filled in from a different measure.

## Limits

As in the plan: the energies and the additions by definition are choices; the counts depend on the observables of iteration 123, on the units and on the threshold. Tegmark et al. read through the arXiv HTML by an agent; their macroscopic formulas are order-of-magnitude. One analyst.
