# Iteration 368 · interior cutoff turning-point bracket

Status: complete

Six logarithmic bisections place the sampled turning bracket at scalar thresholds **1843.423 to 1910.953 GeV**. Direct centered 1600-step refits verify a log cutoff slope of −2.33560×10⁻⁵ at the lower end and +1.42809×10⁻⁵ at the upper end. The corresponding log-portal slopes remain positive at +0.0289090 and +0.0287602. This verifies opposite cutoff response signs with both scalar thresholds strictly inside the original domain.

The cutoff values at the bracket endpoints are both near (8.793093×10^{18}) GeV. They are about **0.02185% below** the (10^3) GeV cutoff and **0.13170% below** the (10^4) GeV cutoff. The turning is therefore shallow, consistent with the older positive decade secant. The direct brackets constrain the transition of signs along this numerical branch. They do not prove a unique turning point, bound the whole continuous derivative or exclude other branches. The monotone sampled portal behavior is distinct from the turning cutoff.

Reproduce with `python experiments/2026-12-11-iter368/turning_bracket.py`. [Full output](../../experiments/2026-12-11-iter368/output-turning.txt).
