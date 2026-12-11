# Iteration 284 · smooth physical-coordinate crossing refinement

Status: complete

Two independently reconstructed 120 points pass all five shifted target widths at exact zero mismatch and the original crossing ratio rν=0.02957908008546. The best point has operator (3, 4.5, 1/6), signs (+,−), reconstructed phase 255.756379088°, mass 2.999434072 meV, solar squared sine 0.315313034, atmospheric squared sine 0.447003932, and reactor squared sine 0.022697622. The absolute residuals in width units are (0.079536, 0.565928, 0.118180, 0.039324, 0.694964) in that order. Its independently reconstructed gate is 0.999999999 and the heavy ratio is 1.999999998, both close to their original limits.

The smallest eligible projector distance is 6.1791198×10⁻⁵, with inverse replay agreement within 1.27×10⁻¹⁴. That improves on the original eligible 0.02186018 distance but does not reach the stricter registered projector threshold 10⁻⁷. The tests therefore establish a finite-tolerance shifted target witness for 120, without establishing exact equality to 102 at the common angular point. No result from this local optimizer is a lower bound on the best possible projector distance.

Reproduce with `python experiments/2026-12-11-iter284/smooth_gate.py`. [Full output](../../experiments/2026-12-11-iter284/output-smooth-gate.txt).
