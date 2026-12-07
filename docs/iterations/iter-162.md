# Iteration 162 (2026-12-07): S7, does relaxation predict v/M_Pl? Closed by citation

Probe 201. Node S7 of [`plan-graph.md`](../plan-graph.md). Framework core, step 7: the literature answers the question, so there is no run. Report: [`iter-162-report.md`](iter-162-report.md).

## 1. The question

Class M7 of [`seed-framework.md`](../seed-framework.md), relaxation in cosmological time, is the only published class aimed at the ratio of the electroweak scale to the Planck scale. Its idea: a field slowly scans the Higgs mass during inflation and stops where the Higgs vev turns on. Does it predict the number v = 246 GeV, or v/M_Pl, or only explain why v is small?

## 2. What was read

Read level: an agent's reading of the arXiv HTML.

| paper | read | content used |
|---|---|---|
| Graham, Kaplan and Rajendran 2015, arXiv 1504.07551 | abstract, sections I to IV verbatim; V and VI summary | section I: the mechanism "chooses an electroweak scale parametrically smaller than the cutoff"; "Our models only make the weak scale technically natural". Eq. 8: the field stops where "gM²f ~ Λ^4", where "the slope of the barriers Λ^4/f matches the slope of the potential". The barrier Λ⁴ grows with v (eq. 3), so v follows from g, M, f and Λ, all free. Abstract: "The highest cutoff achieved in any technically natural model is 10^8 GeV". Eq. 10: e-folds N ≳ θH_i²/g², about 10⁴² at the example point of section IV (θ ~ 10⁻¹⁰, H_i ~ 10⁻⁵ GeV, g ~ 10⁻³¹ GeV; agent's arithmetic). Section IV: "an initial phase of inflation with super-Planckian field excursion". Section II: the minimal QCD version "is ruled out by the strong CP problem", fixed by an added slope change |
| Espinosa, Grojean, Panico, Pomarol, Pujolàs and Servant 2015, arXiv 1506.09217 | abstract, sections 1 to 4 verbatim | eq. 15: v² ≃ gΛf/ε; section 3: the relation "can be used to obtain the electroweak scale as a prediction from the model in terms of microscopic parameters", and is used "to get rid of ε ... so that the electroweak scale is reproduced correctly". Eq. 20: cutoff Λ ≲ (v⁴M_P³)^{1/7} ≃ 2 × 10⁹ GeV. Abstract: "no signs of new physics up to a rather large scale, 10^9 GeV, except for two very light and weakly coupled axion-like states" |
| Choi and Im 2016, arXiv 1610.00680 | abstract | relaxion windows: most of the parameter space with m_φ ≳ 100 eV or f ≲ 10⁷ GeV excluded; an allowed region m_φ ~ 0.2 to 10 GeV, f ~ a few to 200 TeV |

## 3. Answer

**Relaxation does not predict v or v/M_Pl.**
1. **v is an input.** It is set by a combination of free parameters (the slope g, the cutoff M, the decay constant f, the barrier scale). In practice one of them is chosen so that 246 GeV comes out ("so that the electroweak scale is reproduced correctly"). The mechanism makes a small v technically natural; it does not fix its value.
2. **It does not reach the Planck scale.** The cutoff is at most about 10⁸ to 2 × 10⁹ GeV. The step from there to M_Pl, a factor of 10¹⁰ or more, is left to other physics. So the class does not address v/M_Pl as a whole, only v/Λ with Λ ≤ 10⁹ GeV.
3. **Its cost is in cosmology.** It needs inflation far longer than 60 e-folds (about 10⁴² at one example point) and a super-Planckian field excursion. The minimal QCD version fails the strong-CP bound.
4. **Its predictions are new light particles.** These are a relaxion, mixed with the Higgs, in allowed windows of mass and coupling. They are not numbers among the 32 inputs.

## 4. Consequence

- **S7 closes negative.** Class M7 is annotated: it is aimed at v/M_Pl, but takes v as an input and stops below 10⁹ GeV.
- **v/M_Pl stays unexplained by any class in this repository's frame.** The two classes that explain "near special point" values are asymptotic safety, which gives one relation (iteration 158), and relaxation, which gives naturalness, not a value.
- **No row is sealed.** The relaxion windows are parameter regions, not predictions with a centre.

## 5. Limits

- One reader. The critique by Gupta, Komargodski, Perez and Ubaldi was not read: the identifier supplied was wrong.
- Later relaxion work (2017 to 2026) was read only through one abstract.
