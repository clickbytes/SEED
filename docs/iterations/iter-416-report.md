# Iteration 416 · small cutoff bands reduce the portal separation of two branches

Status: complete

At fixed light/heavy masses, eight new event-aware roots pass the natural-threshold and endpoint checks for the four predeclared cutoff offsets. The largest absolute endpoint residual is (3.61×10^{-16}). For two positive portal values (p,q), their symmetric relative boxes first touch at half-width (|p-q|/(p+q)).

| Original depth fraction | Relative cutoff half-band, approximately | Portal half-width at exact cutoff | Smallest sampled portal contact for the cutoff band |
|---:|---:|---:|---:|
| 1/8 | 5.466 ppm | 0.658956% | 0.589387% |
| 3/4 | 32.795 ppm | 1.614159% | 1.443737% |

For both cases, the closest portal pair puts both roots at the lower cutoff edge, toward the turning point. Allowing the ±20%-of-depth cutoff band lowers the sampled portal half-width required for contact by about **10.56%**. The box calculation gives concrete examples of joint ambiguity when the portal half-width reaches that level, within this model and these fixed inputs. A smaller width separates the sampled pairs only. Neither the interval between samples nor actual experimental and theory errors are certified here.

Reproduce with `python experiments/2026-12-11-iter416/branch_contacts.py`. [Full output](../../experiments/2026-12-11-iter416/output-contact.txt).
