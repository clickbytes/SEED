# Iteration 429 · direct F1/F2 solution at the midpoint portal

Status: complete

The arithmetic midpoint of the two matched-cutoff portal values is κ=0.05807434038587092. With both masses fixed, the direct 1600-step solution gives **1874.678679 GeV** for the scalar threshold and **(8.793092012×10^{18}) GeV** for the cutoff. The scalar is 1.48959% below the log-linear scalar estimate of 1903.026043 GeV and 0.54700% below the stationary scalar of 388. The recovered cutoff is 0.0109423% below the shared outer-pair cutoff, just **0.0156 ppm above** the stored stationary reference.

All three RK resolutions pass the natural heavy threshold and both endpoint equations with no active bounds. The largest absolute direct endpoint residual is (4.30×10^{-16}), and a forward re-fit recovers the portal and heavy mass. The full 400-to-1600 variation in scalar threshold is about (1.26×10^{-4}) GeV.

The check places the intermediate portal target close to the cutoff minimum, with a threshold between the two known branches. A log interpolation of their scalar estimates misses the true F1/F2 point. This finite calculation supplies one intermediate solution at prespecified portal rather than a unique inverse over the entire range or an experimentally justified precision.

Reproduce with `python experiments/2026-12-11-iter429/midpoint_portal.py`. [Full output](../../experiments/2026-12-11-iter429/output-midpoint-portal.txt).
