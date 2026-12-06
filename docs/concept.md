# Concept note

> **Status (2026-12-07):** Historical statement of the idea. Current state: [summary.md](summary.md), [findings](../findings/README.md); how the work is steered now: [lessons.md](lessons.md) (iteration 111).


**Status:** research concept. Hypotheses unverified.
**Working names:** SEED, ZIP, ATLAS are successive stages of one idea, not three approved projects.
**Last revised:** 2026-12-06
**Read next:** `research-strategy.md` (how to steer), `verdicts.md` (what the evidence says so far). This note is kept as the historical statement; its single "main hypothesis" is replaced there by a ladder of weaker ones.

---

## 1. The question

Physical equations use many constants, parameters, functions and coefficients.
Do some of them follow from one shared mechanism — a mathematical "seed" not
yet identified?

The goal widened during the discussion that produced this note. It is not only
about deriving constants from one number. It is about whether there is a
shared mathematical structure that could simplify a substantial part of the
equations used in physics and astrophysics, and perhaps provide one scalable
way of describing physical objects.

A candidate solution could be:

- a single constant or dimensionless parameter;
- a shared function whose form depends on dimensionality, scale and complexity;
- a family of functions, a tensor, an operator, an invariant, or a composition rule;
- an algorithm that generates equations;
- a minimal mathematical language for representing laws and objects.

**Aspirational target:** simplify 90% of the equations in a defined corpus.
This is a target, not a forecast, a result, or an assumption of feasibility.
It is not a claim about 90% of mathematics or physics.

## 2. How the idea evolved

| Stage | Question | Working name |
|---|---|---|
| 1 | Do physical constants and parameters share an origin? | SEED |
| 2 | Is there a common denominator that compresses many equations? | ZIP |
| 3 | Could that element be a function adapting to dimensionality and complexity? | ZIP / metafunction |
| 4 | Is there a universal way to describe an object's structure, including magnetism? | ATLAS |
| 5 | Could one composition operator generate the next level of organisation of matter? | ATLAS / composition operator |

The stages do not exclude each other, and it is not settled whether they
should be one project, modules, or separate projects.

## 3. SEED: constants

The starting example was the Einstein field equation

$$R_{\mu\nu}-\tfrac12 Rg_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}.$$

**Important correction to the original framing.** Not all of the constants
involved were introduced by Einstein, and they are not arbitrary stabilising
coefficients. Dimensional constants have unit-dependent numerical values, and
the post-2019 SI *defines* `c`, `h`, `k_B` and `e` exactly. Their SI values are
therefore not independent physical puzzles. π is not an experimental constant
and must not be searched for as one, though it is allowed inside functions
where geometry puts it there.

Hypothesis: `C_i = f_i(Ξ)` for some shared parameter or structure Ξ. The `f_i`
must be constrained and independently justified. Choosing a separate function
per constant permits trivial fitting and is not a discovery.

Planck units show that gravity, quantum mechanics and relativity can be
combined dimensionally. They do not show that the constants have one physical
seed, nor that the Planck length is a minimum length.

**Dimensionless quantities are the better starting point**: α, `m_p/m_e`,
`G m_p^2/(ħc)`, `Λ ℓ_P^2`. Definitional and algebraic dependencies must be
removed first — for example, `[G m_p^2/(ħc)] / [G m_e^2/(ħc)] = (m_p/m_e)^2`
is not a new law, and α and `1/α` are not two independent data.

Six competing (or possibly complementary) readings of what a "seed" would be:
a fundamental scale or resolution; a property of the vacuum; a deeper scalar
field setting the couplings; geometry, topology or symmetry; a relation or
information-exchange rule; a shared high-energy state. None is established.

## 4. ZIP: compressing equations instead of hunting one number

The known gravitational compactness parameter `Ξ_g = GM/(rc²)` already carries
a family of equations: orbital speed `c√Ξ_g`, escape speed `c√(2Ξ_g)`, static
time dilation `√(1-2Ξ_g)`, potential `-c²Ξ_g`, redshift `(1-2Ξ_g)^(-1/2)-1`.
This is a known shared algebraic sub-structure, **not a new theory**. It is in
this project as the baseline to beat. (Newtonian forms hold only in their
approximation; the Schwarzschild forms apply to static observers outside the
horizon; rotation needs further parameters.)

Similarly, many domains use a relative-energy ratio: `GM/(rc²)`, `E_k/(mc²)`,
`k_B T/(mc²)`, `ħω/(mc²)`, `ρ/ρ_crit`. A shared *form* of ratio does not imply
a shared physical mechanism, and massless objects need a different reference
scale than `mc²`.

### Three kinds of compression

| Level | What is achieved |
|---|---|
| I. Notation | Shorter writing through shared definitions and symbols |
| II. Mathematical | Fewer independent variables, rules or operations at the required accuracy |
| III. Physical unification | Different laws derived from the same justified principles, with independent predictions |

Shortening notation is not information reduction, and neither is a law of
nature. The metrics in `seed.metrics` currently measure level I only, and say so.

## 5. The adaptive metafunction

The shared element may not have one fixed analytic form. It may generate
different functions depending on the problem: `F(x; d, s, Γ, θ)` with state
`x`, dimensionality `d` (of space or of state space — distinguish them),
physical scale `s`, geometry/relations `Γ`, and few explicit extra parameters `θ`.

Flux conservation for a radial point source in flat space gives `F(r,d) ∝ r^(1-d)`:
constant in 1D, `1/r` in 2D, `1/r²` in 3D. That is known geometry plus Gauss's
law, not a hypothesis about extra dimensions — but it does show one rule
generating a family of functions.

Seven levels of abstraction a solution could live at: shared constant; shared
composite parameter; shared function; adaptive function family; universal
operator; equation-generating algorithm; minimal law-generating language.

**Search-space size.** A language with 20 operations gives 20^n ordered
sequences of length n (10^26 at n=20). That is combinatorial illustration, not
a count of valid or distinct functions. Expression trees, arity, types and
algebraic equivalence all change the real size. Dimensional constraints,
typing, symmetry, canonicalisation and heuristics are required instead of
brute force.

## 6. ATLAS: a universal signature of physical structure

The newest direction shifts from equations to the **mathematical
representation of a physical object**, from which observable properties can be
derived. Not a big table of properties — a minimal, informationally
sufficient representation that predicts properties *not* given as input.

Scale hierarchy (levels of description, not a literal production chain —
leptons are not made of quarks, stellar plasma needs no stable molecules, and
quark substructure remains hypothesis):

```
hypothetical substructure (optional, unconfirmed)
  -> elementary particles: quarks, leptons, fields
  -> hadrons
  -> nuclei + electrons
  -> atoms
  -> molecules / lattices / collective structures
  -> macroscopic matter
  -> planets, stars, astrophysical systems
```

A working candidate list of signature slots: energy, charge, spin/angular
momentum, magnetic properties, structural geometry, binding energy, internal
relations, dimensionality, observation scale, thermal state, information and
correlations, symmetry. Not all are meaningful at every scale (the temperature
of a single isolated particle, for instance), and some are model *outputs*
rather than inputs. **If the aim is to predict magnetism, the target magnetic
moment must not be an input.** The representation may end up a scalar, vector,
tensor, relation graph, distribution, correlation function or operator; forcing
a single number is not allowed if it loses needed information.

**Magnetism as a probe**, from electron spin through quark-gluon dynamics in
the proton, the neutron's non-zero moment at zero total charge, atomic and
molecular contributions, collective order in iron, up to the geodynamo and
solar plasma. This does not mean the mechanisms are the same at every scale.
Keep moment, field, susceptibility, magnetisation and source dynamics distinct.

**Same composition, different properties** — the cases any representation must
separate: diamond vs graphite; iron below vs above the Curie point; the
neutron's zero charge and non-zero moment. These are implemented as the
control set in `seed.atlas.control_set`.

**Composition operator:** `Φ_{n+1} = C(Φ_n^(1), …, Φ_n^(k), R)`. The key
question is whether one abstract rule can act across scales without storing a
separate set of laws per kind of object. Binding energy, non-additivity,
correlations, entanglement and boundary conditions all have to be accounted
for. Composing a system is not the same as changing observation scale.

### Working hypotheses

| ID | Candidate | Initial priority |
|---|---|---|
| H1 | Relative binding energy | high |
| H2 | Electromagnetic configuration of the structure | high |
| H3 | Geometry of internal relations | high |
| H4 | Universal correlation function | high |
| H5 | Composition operator for matter | high |
| H6 | Tensor of physical properties | high |
| H7 | Fundamental frequency or spectrum | medium |
| H8 | Degree of order and symmetry | high |
| H9 | Informational complexity of the structure | medium |
| H10 | Scale-independent universal invariant | exploratory |

Priorities are organisational, not estimates of probability. Magnetism is a
probe; it cannot stand in for the strong, weak and gravitational interactions.

## 7. Existing science to compare against

Dimensional analysis and the Buckingham Π theorem; the renormalisation group;
effective field theories; variational principles; correlation and response
functions; the dynamic structure factor; Planck units; Kaluza–Klein; GUTs;
dilaton models; Eddington's and Dirac's historical attempts (large-numbers
hypothesis, 1937); symbolic regression; AI Feynman; dimensionless learning.

The closest references for the ATLAS direction are RG, EFT, correlation and
response functions, and multi-scale representations. The project must show
whether a proposed signature adds anything beyond their combination.
Stationary action is already a shared formalism for generating equations of
motion; it is a reference point, not a discovery to be re-announced. None of
the above has been independently reviewed in this repository yet.

## 8. Main hypothesis, as handed to the next researcher

> Investigate whether there is a shared, adaptive mathematical structure able
> to represent and generate physical laws and object properties across scales.
> Do not restrict the search to a numerical constant: consider functions,
> operators, correlations, invariants, relations and recursive composition
> rules. Pay particular attention to linking the internal structure of matter
> to its energy, magnetism, spin, symmetry and other observables. The solution
> must be testable, must genuinely compress information, and must predict
> unseen data. Do not assume the hypothesis is true. Demonstrate its limits and
> compare it against existing formalisms.

**Final aim:** not another large collection of equations, but a test of
whether a simpler mechanism generates many of them and lets object properties
be derived from a minimal, scalable representation.

## 9. Naming

| Name | Expansion | Scope |
|---|---|---|
| SEED | Search for Emergent Equation Dependencies | shared origin of parameters |
| ZIP | Zero-redundancy Invariant Physics | compression of laws |
| ATLAS | Adaptive Theory of Layered Atomic Structures | multi-scale signature of matter |
| Ξ | symbol for the hypothetical shared seed | working symbol |

`ATLAS` is already a CERN experiment and its expansion is narrower than the
current scope; a public repository should consider a distinguishable name. The
package is called `seed` for now. Possible links to NOVA, REL/REL-VM, GENESIS
and NICENEIL were raised but no architectural dependency has been accepted.

## 10. Open questions

- One representation, or a hierarchy of complementary operators?
- Which properties are genuinely independent and which are derivable?
- What information must survive a change of scale for predictions to hold?
- Can a rule select effective degrees of freedom without a hard-coded catalogue?
- Is the compression larger than existing methods give, and does it yield new predictions?
- What is a realistic limit on coverage and complexity reduction at fixed physical correctness?
