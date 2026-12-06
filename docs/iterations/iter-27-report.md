# Iteration 27 report (2026-12-06)

Plan: [`iter-27.md`](iter-27.md). Output: `experiments/2026-12-06-iter27/output-iter27.txt`. Probe 075.

200 random subsamples with 4 equations per domain (12 domains, 48 equations; about 9.5 classes per subsample), each compared with 20 shuffles of its own domain labels.

| statistic (real minus shuffled) | mean | sd | subsamples where real is lower |
|---|---:|---:|---:|
| cross-domain class count | -0.77 | 0.99 | not recorded |
| concentration ratio (distinct domains / members) | -0.095 | 0.059 | 96% |

Registered prediction (count within 1; ratio not lower by more than 1 sd): **violated**. The concentration is stronger than the 1 sd allowed (1.6 sd).

## Reading

- **Balancing domains does not remove the concentration; it makes it clearer.** In 96% of balanced subsamples the real classes span fewer domains per member than shuffled labels do, and the real count of cross-domain classes is slightly below the shuffled one. With the domain imbalance of the one-author corpus removed, forms are *domain-specific* rather than shared.
- Together with iterations 24 and 26 this is a consistent, if limited, picture: in this corpus, shared functional forms are a mix of generic proportionalities (which carry no domain information) and domain-specific templates (which carry the opposite of a unity signal). The first-pass reading of "shared forms across domains" has no support from any of three controls.
- Limits: 4 equations per domain is small (classes per subsample about 9.5); the corpus is textbook and one-author; the analogy classes are defined by the engine's own canonical forms.

## Next

```mermaid
graph TD
  I27([iter 27]) --> Q1[28Q1 same controls on the chemistry/biology/economics corpus: is concentration also there]
  I27 --> Q2[29Q2 final wrap-up: summary rewrite for the owner, one page, graph of next steps]
  Q1 --> Q2
```
