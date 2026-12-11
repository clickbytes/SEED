# Iteration 240 · what the recorded L11 endpoint actually selects

Status: complete

All six published simultaneous F1/F2 roots lie strictly between adjacent recorded (y_N) values with an interior minimum and an endpoint minimum. For (M_S=10^9) GeV the brackets in decreasing endpoint order are (0.27, 0.28), (0.25, 0.26) and (0.15, 0.20). For (M_S=10^3) GeV the middle bracket is (0.26, 0.27), and the other two match. This bracket test uses sampled locations, with no interpolation or extrapolation.

Moving from the full to the reduced Planck endpoint changes the heavy mass selected by simultaneous F1/F2 by factors **2.44–2.56**. Changing (M_S) from (10^9) GeV to (10^3) GeV at a fixed endpoint changes it by **1.31–6.23%**. The common interior points (y_N=0,0.10,0.15) move their reported touching scales by at most **0.06322%** under all three endpoint conventions. Thus within this recorded grid the strong endpoint dependence belongs to the selected edge, while interior configurations stay nearly unchanged.

At (M_S=10^9) GeV and endpoint (M_{m Pl}/sqrt2), the first endpoint point has (|\beta_\lambda|=3.48\times10^{-7}), smaller than the largest interior (|\beta_\lambda|=1.06\times10^{-6}). A small slope by itself cannot distinguish the two classes at this resolution. Use the minimizer location alongside a transition bracket or rerun with finer resolution when the classification is consequential. The recorded table supplies no independent numerical error estimate for these differences, and the script does not solve the RG flow anew.

The [source snapshot](../../experiments/2026-12-11-iter240/l11-source.txt) comes from `THEORY-OF-OBJECTIVITY/analysis/l11-tangency/output.txt` at local revision `c9946cb371c8ea8a7d79e251bcbbe72737149b00`. Its SHA-256 is `7a89760036c72752972496f00dfd6c67886b3ff4d7d75c715bcbe7743b0c917c`.

Reproduce with `python experiments/2026-12-11-iter240/check_l11.py`. [Full output](../../experiments/2026-12-11-iter240/output-l11.txt).
