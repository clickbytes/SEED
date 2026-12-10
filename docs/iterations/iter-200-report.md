# Iteration 200 · shared vectorlike phase profile points to a new tension

The [registered holdout profile](iter-200.md) checked all three feasible components of 199. The lepton Dirac phase and effective Majorana mass never entered the original compatibility gate. Quark Jarlskog sign selected the common CP orientation, without using the observed lepton phase. All evaluated witnesses respected the tau-row invariant and Majorana triangle checks.

| Operator | Alignment | Lepton δ reached in positive-quark-CP convention | mββ reached |
|---|---|---:|---:|
| (3,1/2,3/2) | 120 | 98.03°–115.83° | 2.409–2.701 meV |
| (6,2/3,9/2) | 120 | 97.51°–115.84° | 2.409–2.718 meV |
| (6,2/3,9/2) | 102 | 97.22°–114.75° | 3.026–3.161 meV |

No positive-quark-CP witness with lepton phase in [180°,360°) was found in the separately targeted runs. This is a finite-optimizer statement. The ranges reached omit numerical proof of global boundaries and physical radiative or matching corrections. The effective-mass ranges reached separate the alignments in this subset and differ from the earlier model without the shared factor. The chosen atmospheric mass scale enters mββ linearly.

The reached phase ranges lie below the low end 125° of the 125°–365° three-sigma projection in NuFIT 6.1 for normal ordering with IC24+SK. This externally checked comparison is retrospective and shares mixing inputs with the original gate. It suggests tension, rather than a calibrated joint exclusion. The next physical check is whether the quark-sign alignment forces the same lepton-half-circle across the admissible continuum or other viable components. [NuFIT reference](https://www.nu-fit.org/sites/default/files/v61.tbl-parameters.pdf#page=1).

Run `python experiments/2026-12-11-iter200/lepton_holdout.py`. [Full output](../../experiments/2026-12-11-iter200/output-holdout.txt).
