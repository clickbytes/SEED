# Iteration 306 · physical replay of the exact 255-degree pair

Status: complete

All six verified archived trials at reactor sine-squared 0.02157 were reconstructed independently in physical coordinates. Both alignments attain δ=255°, mass 3 meV, solar sine-squared 0.3171199062 and atmospheric sine-squared 0.4443196065. The largest mass difference from 3 meV is (2.30\times10^{-13}) meV. At common r=0.0297 and with the lightest mass zero, scaling the direct Takagi masses reproduces atmospheric and solar splittings of 0.0025083861790 eV² and 0.000074499069517 eV².

The best verified original gates are 0.9796096002 for 102 and 0.9945247665 for 120, with heavy mixing 1.9592192004 and 1.9890495329 respectively. Every replay retains the original gate and physical bounds and reproduces the saved quark Jarlskog orientation. The five stored scalar normal-ordering NuFIT 6.1 intervals used in 258 contain each replay for both analysis variants. The common atmospheric splitting is also inside both tabulated scalar one-error intervals. These separate checks preserve the limitation of the source projections.

One follow-up is to compare the signed CP-odd electron-row Majorana invariant Im[(Ue2 times Ue3 conjugated)²] after fixing the same physical convention in both witnesses. Identical masses and mixing moduli together with the same effective mass fix the cosine of the relative phase, leaving its sign as a distinct check. Equality or opposition of this invariant would describe a property of the pair and would need a separate observable proposal before it could be tested.

Reproduce with `python experiments/2026-12-11-iter306/independent_pair.py`. [Full output](../../experiments/2026-12-11-iter306/output-independent.json).
