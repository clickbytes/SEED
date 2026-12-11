# Iteration 273 · common-input separation under wider physical splittings

Status: complete

Common-input mass separation survives the full angular half-widths in every one of the four physical splitting rectangles of 261, even with their whole implied ratio domains included and the atmospheric scale coupled to the solar splitting in each ratio cell. The certified lower absolute gaps are as follows. The adaptive proof stops once a cell separates, so especially the three-error minima are conservative, not estimates of the attained gap.

| Atmospheric input / width | Certified lower absolute gap (meV) | Unresolved cells |
|---|---:|---:|
| IC23 / one quoted error | 0.01833331969747 | 0 |
| IC23 / three-error rectangle | 0.00000177379227630 | 0 |
| IC24 / one quoted error | 0.02128627464854 | 0 |
| IC24 / three-error rectangle | 0.00000927278828849 | 0 |

The broad IC23 and IC24 tests used 9,776 and 8,776 evaluated boxes and required adaptive angular depths of three and one, respectively. Every mass pairing remained separated after the signed differences were scaled by the same positive allowed atmospheric factor. The E17 restrictions and the kinematic rejection of the higher 102 root also remain in force. This certifies a comparison at common oscillation inputs within the rectangular stress domains. It says nothing about overlap when the inputs differ between the alignments or the joint statistical confidence of any point.

Reproduce with `python experiments/2026-12-11-iter273/physical_common.py`. [Full output](../../experiments/2026-12-11-iter273/output-physical-common.txt).
