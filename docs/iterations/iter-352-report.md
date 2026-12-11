# Iteration 352 report · CKM-only equality test

Status: complete

Probe 391 reused all eight valid original 317 pairs at the second exact crossing (phase 255°, reactor 0.021552683866168, splittings 0.002514 and 0.0000745 eV²). Internal \(y_s\) and heavy-ratio differences were unconstrained, but each point still had to meet the original heavy cap and all full gates. The three CKM quantities were directly reconstructed for every endpoint, with no common-sign or analytic-redundancy assumption.

All eight terminal points passed physical replay, and none attained simultaneous CKM equality at the preregistered scaled tolerance of 10⁻⁸. The two terminal ranges were 0.100494–0.100634 and 0.0659727–0.0661131. The best starting CKM-only mismatch was 0.12128299. The best terminal mismatch **0.0659726911** had raw 102−120 CKM differences \((-0.000168230,+0.000417248,-0.357824°)\) and internal differences \((+0.0519697,-0.0213674)\). Both gates were close to 0.99999998 and the 120 heavy ratio to 1.99999998. Two solver runs reported success, although the best endpoint was accepted by physical replay, not by solver status.

Thus removing the two internal objectives reduced the attained CKM mismatch but did not make it vanish in these searches. No global exclusion or independent empirical evidence follows. Reproduce with `python experiments/2026-12-11-iter352/ckm_only.py`. [Full output](../../experiments/2026-12-11-iter352/output-ckm-only.txt).
