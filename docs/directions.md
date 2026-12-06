# Directions not yet covered

> **Status (2026-12-07):** Analysis written early (iteration 12 era); several directions were run later (see [timeline.md](timeline.md)), others dropped (see [negatives.md](negatives.md)). Not a to-do list.


**Status:** analysis, backed by first measurements in
[`experiments/2026-12-06-directions/`](../experiments/2026-12-06-directions/notes.md).
Nothing here is a result about physics. Several items are results about
*what is worth searching for*, which is what this note is for.

The concept note lists candidate structures (a scale, a field, a geometry, a
metafunction, a composition operator). Reading it again, what it lacks is not
more candidates. It lacks four things a search needs before it starts: a
definition of the target, a null hypothesis, a way to tell a hit from a
coincidence, and the right baseline. Most of the directions below fill one of
those holes.

## 1. Three guesses, tested

The starting point was three informal guesses. Each was run against real
numbers (CODATA 2022 for the sourced values) with a null model.

| Guess | What it becomes, precisely | Outcome |
|---|---|---|
| "Maybe the constants form some scalar" | How many independent pure numbers can the dimensional constants form? | Eight constants (`c G ħ k_B e ε₀ m_e m_p`) form exactly **3**: α, m_p/m_e, G m_e²/(ħc). Adding `h`, `μ₀`, `σ_SB` adds three more whose values are 2π, 1 and π²/60 — pure mathematics, i.e. those constants were redundant. `k_B` appears in none: it converts units. |
| "Maybe they have a distribution" | Leading digits of the CODATA table; log-spacing of the nine charged-fermion masses | The table is close to Benford (χ² = 12.9, p = 0.11) and nowhere near uniform (p ≈ 10⁻⁵²). That is a statement about units, not about a seed. The nine masses are consistent with random draws on a log scale (p = 0.50) — a weak test with nine points, but it is the null any pattern has to beat. |
| "Number them 1, 2, 3, 4 and see" | Even spacing of the mass ladder; geometric progression in generation number; integer powers of one small number; Koide's relation | Ladder: irregular, indistinguishable from random. Geometric: no (m₂²/(m₁m₃) = 12.3, 4.3, 0.45 instead of 1). Integer powers: no better than 45% of random sets. **Koide: yes** — Q = 0.6666605 ± 0.0000068 against 2/3, with generation number entering as a phase 2πn/3. |

### What the third guess gets right

Numbering things and looking for regularity is one of the most productive
moves in the history of physics, and one of the most treacherous.

| It worked | It did not |
|---|---|
| Balmer (1885), a schoolteacher, fitted four hydrogen lines with integers 3, 4, 5, 6 and predicted the rest. Quantum mechanics followed. | Titius–Bode: planetary distances from 0, 1, 2, 4, 8… failed at Neptune. |
| Mendeleev ordered elements by a running number and left gaps; the gaps were filled. | Eddington derived 1/α = 136, then 137. The value is 137.036. |
| Gell-Mann ordered the baryon decuplet by strangeness 0, 1, 2, 3; masses step by ≈150 MeV (1232, 1385, 1530) and he predicted the Ω⁻ near 1680. Found at 1672. | Lenz (1951): m_p/m_e = 6π⁵. Good to 2×10⁻⁵ then; off by 10⁶ standard uncertainties now. |
| Koide (1981) predicted m_τ = 1776.97 MeV when the measured value was 1784. It is now 1776.86 ± 0.12. Still unexplained. | Tribimaximal neutrino mixing (sin²θ₁₂ = 1/3, sin²θ₂₃ = 1/2, θ₁₃ = 0) was killed in 2012 when θ₁₃ was measured to be about 8.5°. |

Three things separate the columns, and all three are checkable:

1. **The index counted something.** Shell number, strangeness, generation.
   A rank in an arbitrary list of unrelated constants counts nothing, which is
   why the nine-rung ladder shows no structure. Exact integers and simple
   rationals in physics come from counting — representations of symmetry
   groups, topological invariants, nodes of a wavefunction — so that is where
   to look for them.
2. **The regularity came from hidden composition.** Balmer's integers were
   electron shells, Mendeleev's periods were shell closures, Gell-Mann's
   steps were strange quarks. Each success was an ATLAS-type discovery made
   from the outside. This ties the "number them" instinct to the composition
   operator rather than to the constants themselves.
3. **It predicted before the measurement.** Every entry on the left made a
   prediction that could have failed. Every entry on the right was a fit, and
   more digits or more data ended it.

## 2. Gaps in the current plan

Ordered by how much each one changes what the repository should do next.

### D1. Determinacy: what a law says beyond its units — *the missing baseline*

Buckingham's theorem says an equation among n quantities whose dimensions have
rank r is really a relation among k = n − r pure numbers. If k = 1, the whole
law is "one dimensionless group equals a constant": once you know which
quantities matter, dimensional analysis writes the formula.

Measured on the corpus: **31 of 50 equations (62%) are fixed by their units up
to one pure number**; 11 more are power laws with one number and a few
rational exponents; only 8 are genuine functions. The 15 distinct pure
numbers involved (1/2, 4π, 3/5, 1/(8π)…) are geometry and counting. None is
measured.

This reframes ZIP. A corpus of textbook formulas has very little left to
compress once units are accounted for, so a claim of "compressing N equations"
has to be measured on the residue — the pure numbers, the exponents and the
handful of functions — not on node counts. The current metric `K` does not do
that. Methodology rule 10 ("compare against dimensional analysis") has had no
implementation until now.

*Next:* promote `determinacy.py` into the package; report `K` on the residue.
*Kill criterion:* if the residue of a 150-equation corpus is still only
rational numbers and π, ZIP at the level of closed-form equations is finished,
and the question moves to D11.

### D2. Analogy: the same form in different symbols — *the miner's blind spot*

`seed.mining` matches sub-expressions only when the symbols are identical, so
it cannot see that Newton's and Coulomb's laws are one form. It found zero
cross-domain shapes. (Correction, iteration 24: the count of cross-domain classes is the same under shuffled domain labels, so it carries no evidence about domains; see `iterations/iter-24-report.md`.) With symbols abstracted away, the same corpus gives:

- `y ∝ x₁x₂ / x₃²` — Newtonian gravity and Coulomb force;
- `y ∝ x₁ / x₂²` — gravitational and electric field strength;
- `√(1 − P)` with P dimensionless — gravitational time dilation and the
  Lorentz factor; the same factor sits inside 5 laws across 2 domains.

The last one is real physics, recovered mechanically: the gravitational
factor is the special-relativistic one with v² replaced by 2GM/r, the square
of the escape speed. The first two are the 3-dimensional Gauss law of the
concept note §5.1.

*Next:* proper anti-unification (track which placeholders repeat, type them by
dimension) and run it on a larger corpus. *Kill criterion:* every class found
is either plain proportionality or already explained by a shared differential
equation — in which case, again, D11.

### D3. Chance calibration and the evidence budget — *rule 2 as a measurement*

"Do not do numerology" is a prohibition. It can be an instrument instead:
rerun the same formula search on thousands of random targets and see how
often chance does as well. `numerology_meter.py` does this over all
expressions with up to four leaves.

- 1/α: best match (6 + (5/e)⁸) is off by 3×10⁻⁵, and 76% of random numbers
  near 137 are matched at least that well. Nothing there.
- m_p/m_e: 6π⁵ stands out at exactly three leaves (p = 0.009), fades to
  p = 0.027 after correcting for choosing the size afterwards, and to p = 0.44
  if four-leaf formulas are admitted. A 1-in-40 coincidence, which is what
  one expects to meet after testing a few constants.
- A random number is matched to about 2×10⁻⁵ by *some* four-leaf formula. To
  be a 1-in-1000 event a match must be better than about 2×10⁻⁸.

The companion idea is an **evidence budget**: a number measured to relative
precision δ carries log₂(1/δ) bits, and a formula that costs more bits to
write than that can never be confirmed by it. 1/α carries 32.6 bits and
m_p/m_e 35.7, which pays for roughly eight tokens. G carries 15.4 and m_τ
13.9: about four tokens, so no formula for G alone can ever be more than a
coincidence at today's precision.

*Next:* make this the gate for roadmap stage 5 — no candidate is ranked
without its chance-calibrated p and its budget.

### D4. The parameter ledger — *defining the target*

The registry flags α and m_p/m_e as targets. That is the wrong list. The
Standard Model has 19 parameters (3 gauge couplings, 9 charged-fermion
masses, 4 quark-mixing parameters, 2 Higgs parameters, the strong CP angle),
26 or 28 with neutrino masses and mixing, plus about six for cosmology and
one for gravity. Those,
not the 355 rows of CODATA, are the independent data. Almost everything else
is derived, and some of it spectacularly: the electron g-factor is known to
42 bits and nearly all of them follow from α through QED.

m_p/m_e is not on the fundamental list. Only about 1% of the proton's mass is
the masses of its quarks; the rest is QCD dynamics, set by where the strong
coupling becomes large. The electron mass comes from an unrelated mechanism.
A formula giving m_p/m_e from α alone would have to connect two things the
theory treats as independent, which is a reason for suspicion in advance.

The same mechanism explains the "large numbers". m_Planck/m_p ≈ 10¹⁹ is of
the order of exp(2π / (7 α_s)) with α_s ≈ 1/52 at the Planck scale: an
exponential of an ordinary number. Large dimensionless ratios should be searched in log space.

*Next:* a `ledger` in the registry: each parameter marked independent,
derived (from what, by which theory, to how many bits), or conventional.

### D5. Scale dependence — *the constants are functions*

The couplings change with energy. 1/α is 137.036 at rest and about 128 at the
Z mass. Any relation among "the values" has to say at which scale, and most
numerology silently picks the low-energy ones.

Followed upward, the three gauge couplings (1/59, 1/30, 1/8.5 at the Z mass)
converge: to within 4 units near 10¹⁴ GeV in the Standard Model, and to
within 1 unit near 10¹⁶ GeV with supersymmetric particle content (one-loop,
from `constant_patterns.py`). This is the one place where "several constants
from one" has quantitative support, and where the `C_i = f_i(Ξ)` of the
concept note has a concrete form: Ξ is a unified coupling and the f_i are
fixed by group theory plus the running. Unified models also relate masses
(m_b = m_τ at the unification scale) and predict sin²θ_W = 3/8 there.

*Next:* store couplings with their scale and scheme, and compare only at a
common scale. This is a literature task (roadmap stage 2) before it is code.

### D6. Flavour — *the periodic table nobody has explained*

Twelve fermion masses in three generations of four types, plus two mixing
matrices: this is where an ordinal index (generation number) is physical and
the pattern is unexplained. It is the legitimate home of the "1, 2, 3" guess.
What exists: Koide's relation, powers of a small parameter (Froggatt–Nielsen),
mass-matrix textures, discrete flavour symmetries, and the null (D10).

Our tests: no geometric progression, no integer lattice, and Koide holding
within 1σ for charged leptons while giving 0.85, 0.73 and 0.67 for quark
triplets. The single-formula chance of landing that close to 2/3 is about
2×10⁻⁵; allowing for a thousand formulas someone might have tried, about 2%.

*Next:* a flavour dataset with running masses at a common scale and proper
uncertainties. *Honest expectation:* twelve numbers cannot discriminate
between many models; the evidence budget (D3) is small.

### D7. Fixed points and universality — *the metafunction already exists*

Concept note §5 asks for a function F(x; d, s, Γ) whose form depends on
dimensionality and symmetry. Physics has one. Near a continuous phase
transition, the exponents depend only on the spatial dimension and the
symmetry of the order parameter, not on the material. Water at its critical
point and a uniaxial magnet share them, and they are computable with no free
parameters (3D Ising: ν = 0.62997, η = 0.03630 from the conformal bootstrap).
Feigenbaum's 4.6692 is the same kind of number: an eigenvalue of a
renormalisation operator, measured in real fluids.

So "pure numbers generated by structure alone" is a solved problem in one
corner of physics, and the mechanism is a fixed point of a scale
transformation. The open question is whether any parameter of D4 is of that
kind. There are hints: the measured Higgs and top masses put the Standard
Model close to the boundary of vacuum stability, and a fixed-point argument
predicted the Higgs mass at 126 GeV before it was found.

*Next:* a benchmark table of universality classes. Iron at its Curie point is
already in the ATLAS control set — the test is whether a signature can predict
its class from dimension and symmetry.

### D8. Integer sequences from structure — *exact targets for ATLAS*

Nuclear magic numbers (2, 8, 20, 28, 50, 82, 126), noble-gas shell closures
(2, 10, 18, 36, 54, 86), multiplet sizes, equal spacing in the baryon
decuplet. These are outputs of composition rules, and they are integers: a
composition operator either produces 2, 8, 20, 28, 50, 82, 126 or it does not.
That is a much harder test to pass by accident than matching a real number
to 5%, and the control set currently has none.

*Next:* add them as targets alongside the discrimination pairs.

### D9. Co-variation — *an empirical signature of a common seed*

If the constants descend from one quantity, then wherever that quantity
differs — in time, in space, near a mass — they must move together in fixed
ratios. Unified models give Δ ln(m_p/m_e) ≈ R · Δ ln α with |R| of a few tens.
Atomic clocks bound the drift of α at the 10⁻¹⁸ per year level; quasar
spectra, the Oklo reactor and primordial nucleosynthesis reach back in time.

This is a test of SEED that needs no formula at all, and the concept note
does not mention it. *Next:* a table of published bounds (literature task).

### D10. The environmental null — *the hypothesis to beat*

The serious alternative to a seed is that there is none: the parameters are
draws from a distribution, filtered by the requirement that observers exist.
It anticipated a small non-zero cosmological constant before one was
measured, the neutrino mixing angles are consistent with random ones, and our
log-uniform test does not reject it for the charged-fermion masses.

Without it the project cannot fail, because "no pattern found yet" always
allows one more formula. With it, every SEED claim becomes a comparison: does
the candidate predict the numbers better than a broad prior does?

### D11. An operator-level corpus — *where unification actually lives*

The corpus holds closed-form algebraic formulas. The compressions physics has
achieved are not of that kind. Four Maxwell equations become dF = 0,
d⋆F = J. Gravity, electrostatics, steady heat flow and potential flow are one
Poisson equation, which is *why* D2 finds an inverse-square class. Quantum
evolution and thermal equilibrium are related by t → −iħ/k_BT. None of this
can be written in the current representation, so ZIP is measuring shadows of
the structure it is looking for.

This is the largest change on the list: differential operators, symmetry
groups and Lagrangians as first-class corpus entries. It should be decided
deliberately, after D1 and D2 show how little is left at the formula level.

### D12. Layered reduction — *parameters as components of deeper ones*

The guess: the parameters of D4 are not the bottom layer; each is a component
of something deeper. That is how every past reduction worked, and inside the
Standard Model it is already partly true
(`composite_parameters.py`):

- The electric charge is literally a component. The photon is a mixture of
  two deeper fields with charges g = 0.652 and g′ = 0.357, and
  e = g · sin(28.7°). Equivalently 1/α = 29.58 + 98.37 at the Z mass.
- The W mass is not free. From α, the Fermi constant and the Z mass it comes
  out at 80.94 GeV by composition alone (+0.7%), and at 80.357 in the full
  calculation, against 80.377 ± 0.012 measured (−0.03%).
- The Rydberg constant, Bohr radius, Hartree energy, classical electron radius
  and Compton wavelength were once separate constants. They are compositions
  of α and m_e.

"Component" has two meanings and both occur: *made of* fewer deeper numbers,
and *a projection of* one larger object — a mixing angle, a matrix whose
eigenvalues are the masses, one coupling seen at low energy.

**The criterion needs no judgement: count.** A composition is worth the
numbers it explains minus the inputs it needs. Each unit of difference is a
relation that can be checked; zero means a relabelling.

| Layer | Explains | From | Relations | Status |
|---|---:|---|---:|---|
| atomic constants and spectra | thousands | α, m_e, nuclei | thousands | verified to 12 digits |
| hadron masses | hundreds | QCD scale, a few quark masses | hundreds | verified to ~1% |
| electroweak (W, Z, photon) | dozens | g, g′, v | dozens | verified to 0.03% |
| fermion masses via the Higgs | 9 | 9 numbers and v | **0** | relabelling |
| unified coupling (hypothesis) | 3 | 2 | 1 | −10% with known particles, −0.1% with supersymmetric ones |
| Koide (hypothesis) | 3 | 2 | 1 | holds to 10⁻⁵, no theory |
| Cabibbo angle from masses (hypothesis) | 2 | 1 | 1 | holds within ~5%; 4-bit budget |

Two things stand out. The fermion-mass layer is where reduction has stalled:
writing each mass as a pure number times one scale saved nothing, although it
did predict that a particle's coupling to the Higgs is proportional to its
mass, which the LHC confirmed. And the electroweak layer shows what a nearly
working composition is worth: the bare prediction missed by 0.7%, the miss
depended on the top-quark mass, and that dependence was used to predict the
top near 175 GeV before it was found. A structured residual is data.

"Made of smaller particles" is one special case of this direction. It has
been searched for directly and no substructure of quarks or electrons has
been seen at the distances colliders reach.

*Next:* extend the D4 ledger into a dependency graph — parameters as nodes,
"composed from" as edges, each edge carrying the precision to which it is
verified. The roots of that graph are, by definition, the current candidates
for the seed. *Rule for stage 5:* every candidate structure reports its
inputs, its outputs and the difference; a difference of zero is not ranked.

## 3. What not to pursue

- **Digit patterns in SI values.** They are artefacts of the metre, the
  kilogram and the second. Benford conformance is the proof.
- **Numbering unrelated constants.** An index helps only when it counts
  something physical (§1). Position in a table does not.
- **One number that generates everything, with unrestricted functions.** Any
  finite list of numbers can be packed into the digits of a single real
  number. Without tight limits on the f_i, the hypothesis says nothing.
- **Formula hunts beyond the evidence budget.** For most parameters the
  budget is under 20 bits; a longer formula is unfalsifiable by construction.

## 4. Suggested order

| Step | Direction | Kind of work | Why now |
|---|---|---|---|
| 1 | D1, D2 | code (prototypes exist) | They correct the baseline and the miner that every later number depends on |
| 2 | D3 | code (prototype exists) | Must gate stage 5 before any metafunction search starts |
| 3 | D4, D12 | data | It is roadmap stage 3 done properly: the ledger, then the dependency graph over it |
| 4 | D5, D9, D10 | literature | Roadmap stage 2; each one may close a branch cheaply |
| 5 | D7, D8 | benchmarks | Give ATLAS targets with exact answers |
| 6 | D6 | data + tests | Small evidence budget; do it after the tools exist |
| 7 | D11 | design decision | Largest cost; decide after steps 1–2 report |
