# Iteration 18 report (2026-12-06)

Plan: [`iter-18.md`](iter-18.md). Output: `experiments/2026-12-06-iter18/output-iter18.txt`. Probes 064-065.

## 18E1: planted 5-leaf shapes (12 shapes x 10 repeats)

| noise | strict recall, max error | strict recall, MDL | shorter shape picked (max error) | (MDL) |
|---:|---:|---:|---:|---:|
| 1e-3 | 87% | 91% | 0% | 8% |
| 1e-2 | 49% | **38%** | 5% | **55%** |
| 3e-2 | 31% | **12%** | 2% | **87%** |

## 18E2: MDL false alarms

0 of 40 random monotone datasets give p < 0.01 under the matched null (gate <= 5%): pass.

## Reading

- **The MDL gain of iteration 17 is a gain for short laws only.** When the planted laws are 5 leaves long, MDL ties max error at the lowest noise and *loses* at 1e-2 and 3e-2 (38% against 49%, 12% against 31%), because it prefers a shorter shape that fits the noisy points nearly as well. The earlier "improvement" (74% to 92%) and this loss are the same prior: **MDL trades recall of long laws for protection against overfitting, and which trade is right depends on how long real laws are.**
- The real laws recovered in this project are short (Kepler 3 leaves, Balmer 4), and most corpus forms are small, though the corpus length distribution was not measured here. For that regime MDL is the better default; for unknown or long laws, both rankings should be reported next to each other. `fit.search` keeps `mode="scale"` as the default; `mode="mdl"` is opt-in.
- The MDL p-value has no false-alarm problem on random monotone data (0/40). Its power against planted laws was not measured separately.

## Next

```mermaid
graph TD
  I18([iter 18 done]) --> F1[19F1 report both rankings together in the CLI output of every law search]
  I18 --> F2[19F2 release v0.2: summary, README, verdicts, owner checkpoint refreshed]
  I18 --> F3[19F3 new road: use the law search on the physics corpus itself: can it recover each equation's one-variable section from synthetic data?]
  I18 --> F4[19F4 stop and wait for the owner on the three open decisions]
  F2 --> R19[iteration 19 report, PR]
  F3 --> R19
  F1 --> R19
  F4 --> R19
```
