# Iteration 257 · atmospheric-scale requirements at the central angles

Status: complete

Write s = m3² and s0 = 0.002514 eV². At fixed ratio, angles and phase, the mass transforms exactly as (m_{etaeta}(s)=m_{etaeta}(s_0)sqrt{s/s_0}). Inverting the relation with the complete outward 252 mass enclosures yields these necessary scale ranges. Endpoints in the table are rounded outward.

| Alignment-120 branch | s for exactly 3.000 meV (eV²) | s for [2.999, 3.001] meV (eV²) |
|---|---:|---:|
| Equal sign | [0.002520092258592, 0.002623478696858] | [0.002518412477096, 0.002625227974154] |
| Opposite sign | [0.001831609619086, 0.001904366725608] | [0.001830388749519, 0.001905636515021] |

Both bands exclude the original scale at the exact 221 angles. The nearest possible entry in the equal-sign window requires increasing s by at least 4.412477096×10⁻⁶ eV². The opposite-sign branch requires a much smaller absolute normalization. Its interval is kinematic and no charged-sector witness is asserted for it.

The saved equal-sign 120 witnesses were checked by separately rescaling the physical neutrino matrix and rebuilding the Takagi decomposition. At s=0.002520 eV² the witnesses enter the mass window. They attain its center at their point-specific s≈0.00252010193326 eV². The 102 central-control witness is already inside the mass window at s0 and needs only a 5.50×10⁻¹¹ eV² conditional shift to hit exactly 3.000 meV. The controls retain the original dimensionless gate and mixing. These are conditional rescalings, with no inference about which scales are permitted by an external atmospheric or solar likelihood.

Reproduce with `python experiments/2026-12-11-iter257/scale_bound.py`. [Full output](../../experiments/2026-12-11-iter257/output-scale.txt).
