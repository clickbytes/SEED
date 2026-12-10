# Iteration 198 · exact CKM conditioning narrows the source of the joint mismatch

The [registered inverse search](iter-198.md) solved for the down rotation using |Vus| and |Vtd/Vts|, then reconstructed the unique rank-one mixing strength for each chosen real seed matrix and down mass ratio. Re-evaluating the reconstructed matrices with the original forward code recovered all three conditioned magnitudes to 10⁻¹⁰. Both cosine branches, four up sign pairs and two neutrino alignments were included in 64 seeded fits.

The best gate improved from 1.46050 to **1.40542**, with 1.00 required. Its quark outputs were α=86.164°, γ=69.045° and |Vtd/Vts|=0.213129, all inside the registered held-out tolerances. The model still missed the original quark–lepton double mass ratio and all three neutrino mixing angles at that compromise. The largest violation was the double ratio, at 1.40542 times its tolerance. The 120 alignment supplied the best witness.

The search did not recover a point meeting all constraints. For the other cosine branch even the smallest heavy mixing found had |B|/M above 37, beyond the registered cap of two; this is a numerical minimum reached, not a bound over the continuum. The present result localizes the leading tension after the CKM inputs are satisfied and removes the need to rediscover the CKM-constrained region by sampling the shared mixing phase blindly. No evidence bits or prospective row are assigned.

Run `python experiments/2026-12-11-iter198/inverse_factor.py`. [Full output](../../experiments/2026-12-11-iter198/output-inverse.txt).
