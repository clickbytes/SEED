# Iteration 152 report (2026-12-07): phenomena grouped by shape, not by field

Plan: [`iter-152.md`](iter-152.md), committed before the run (commit 3a8d71e). Probe 191. Script and output: `experiments/2026-12-07-iter152/shapes152.py`, `output-shapes152.txt`. Described, not gated.

The owner asked whether the seed sorts its ingredients wrongly, and whether phenomena that make similar plots should be grouped together. The 22 observables of iteration 123 were grouped by the angle between their rows of exponents (how each changes when each constant changes): two observables in one group make the same plot, up to scale and inversion, whatever constant is varied.

## Result (rule of the plan)

| shape group | members | fields |
|---|---|---|
| 1, 8 members | proton mass, pion mass, hyperfine splitting, molecular vibration, molecular rotation, Chandrasekhar mass, vacuum energy / m_p⁴, m_e/m_p | hadrons, atoms, molecules, stars, cosmology: **across five fields** |
| 2, 4 members | hydrogen binding, Bohr radius, fine-structure scale, Dirac limit | atoms |
| 3, 4 members | neutron minus proton, electron-capture margin, neutron decay rate, helium fraction | nuclear |
| 6 single | Higgs mass, W mass, dark/baryonic, fluctuation amplitude, muon and tau rates | one each |

9 shape groups against 9 fields; the same groups with or without the unit column. Twelve pairs from different fields have |cos| ≥ 0.90, all inside group 1.

## What makes group 1 (described after the run, not in the plan)

One column: α_s. Through the proton mass (m_p ∝ Λ_QCD, d ln m_p / d ln α_s = 5.44 in iteration 123's basis) it carries 96% of the squared row of the proton mass, the Chandrasekhar mass, the vacuum energy per proton mass and m_e/m_p, and 53 to 79% of the molecular rows. Group 1 is **the shape of the proton mass**: molecules, stars and the cosmological ratio look alike because each contains the proton mass, which is textbook physics. Without the α_s column the electromagnetic phenomena (hydrogen, Bohr radius, fine structure, hyperfine, molecular vibration and rotation, Dirac limit) join into one group of 7: they depend on α and the electron mass only, so they all make the same plot, as the owner guessed for electromagnetism. The nuclear group stays (the quark-mass difference). A residual group (proton mass, Chandrasekhar mass, W mass) is made of the small remainders after the dominant column is removed and is not read.

## What this says

Grouping by shape finds three shapes, each one known ingredient: the proton mass (α_s through Λ_QCD), the electromagnetic pair (α, m_e), the light-quark mass difference. The fields of iteration 148 were close to the shape groups already, except that the proton mass hides inside molecules, stars and the vacuum-energy ratio. No similarity of shape outside these three was found among the 22 observables. For the seed, this confirms lead 44 from another side: the everyday world is a handful of shapes, and the seed's targets are the few numbers behind them (α_s or Λ_QCD, α, y_e, the light-quark masses), not the phenomena.

## Limits

22 observables chosen in iteration 123; first-order exponents; the threshold 0.90 and the basis of the inputs are choices; the analysis of section "What makes group 1" was done after seeing the groups. Proportional rows from definitions are not separated (m_e/m_p is built from m_p). Descriptive only; one analyst.
