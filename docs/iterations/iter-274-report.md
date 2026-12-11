# Iteration 274 · exact event placement restores scalar-threshold sensitivity

Status: complete

The archived midpoint controls reproduced and both archived 800-step roots retained their exact plateau at log threshold half-width (10^{-4}). Inserting the scalar and neutrino threshold coordinates into the RK grid restored nonzero refit secants at that same perturbation.

| Endpoint midpoint | Log κ response | Log Yukawa response | Log heavy-mass response |
|---|---:|---:|---:|
| Lower | +0.0121638723 | −0.0009605427 | −0.0019210854 |
| Upper | +0.0121876880 | −0.0005707943 | −0.0011415886 |

These are the event-aware 800-base-step values. Going from 400 to 800 base steps shifts any central root component by at most (1.93×10^{-9}) relatively and changes the listed secants by at most (8.0×10^{-11}) absolutely. The event-aware central roots have heavy masses about 0.02176% and 0.01721% below the archived 800-step roots at the lower and upper endpoints respectively.

The wrapper evaluates all RK stages on the appropriate limiting branch of each split segment and applies the same jump at the exact scalar event. It preserves the archived beta functions, physics inputs, matching and Newton solver. The recovered response is a numerically stable local finite perturbation in that model. It does not bound physical threshold or higher-order uncertainty.

Reproduce with `python experiments/2026-12-11-iter274/event_check.py`. [Full output](../../experiments/2026-12-11-iter274/output-event.txt).
