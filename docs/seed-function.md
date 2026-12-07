# The seed as an inverse problem: a base of seed functions built on λ

![SEED as an inverse problem: the question as equations, the dimensionless outputs, what the repository has measured, the tree-level dependency graph, the mass hyperbola, running couplings, the Higgs quartic and its critical point, the one-loop criticality relation, the families of seed functions and the interactions as one kernel](figures/seed-function.svg)

**Status.** This page sets out the owner's working framing of the SEED question (2026-12-07), translated and checked. It is a programme, not a result. The figure is drawn by [`scripts/make_seed_function_figure.py`](../scripts/make_seed_function_figure.py); every curve in it is computed, from CODATA/PDG masses written in the script and from the iteration-134 renormalisation-group profile ([`experiments/2026-12-07-iter134/figdata134.json`](../experiments/2026-12-07-iter134/figdata134.json)).

## 1. The question

Treat physics as an inverse problem, like recovering an algorithm from its output. The measured dimensionless constants $O_k$ are the outputs. SEED asks whether a fixed set of laws $K$ and one initialising parameter $\lambda$ (the seed) produce them:

$$O_k = F_k(\lambda;\,K), \qquad \text{Universe} = \text{Execute}(K, \lambda).$$

A search for the seed and its decoder would minimise

$$(\lambda^{*}, F^{*}) = \arg\min_{\lambda, F}\,\bigl[\chi^{2} + a\,C(F) + b\,R(F)\bigr],$$

with $\chi^2$ the misfit to measurement, $C(F)$ the length of the decoder and $R(F)$ its conflict with known physics. The test that counts is out of sample: hide some $O_k$, fit the rest, and predict the hidden ones without refitting.

**The trap.** Without limits on $F$ any number is a seed: the digits of all constants can be interleaved into one real number. That stores the data and explains nothing. A candidate counts only if $F$ is short, written before the comparison, beats random controls, and predicts constants it was not fitted to. This is the repository's method, applied to the seed itself.

The symbol $\lambda$ here is the seed. The Higgs quartic is written $\lambda_H$ and the cosmological constant $\Lambda$.

## 2. Step 1: refactor what is already derived

Before looking for a seed, remove what is not independent. At tree level:

| Quantity | Relation |
| --- | --- |
| W mass | $m_W = g_2 v/2$ |
| Z mass | $m_Z = v\sqrt{g_2^2+g_Y^2}/2$ |
| electric coupling | $e = g_2 g_Y/\sqrt{g_2^2+g_Y^2}$, $\alpha = e^2/4\pi$ (natural units) |
| fermion mass | $m_f = y_f v/\sqrt{2}$ |
| Higgs mass | $m_H = \sqrt{2\lambda_H}\,v$ |
| electric charge | $Q = T_3 + Y/2$ (left-handed: $\nu$: $+\tfrac12, -1 \to 0$; $e$: $-\tfrac12, -1 \to -1$; $u$: $+\tfrac12, +\tfrac13 \to +\tfrac23$; $d$: $-\tfrac12, +\tfrac13 \to -\tfrac13$) |
| QCD scale | $\Lambda_{QCD} = \mu\,e^{-2\pi/(\beta_0\alpha_s(\mu))}$, $\beta_0 = 11 - \tfrac23 n_f$ (one loop) |

Most of the proton's mass is strong-interaction energy set by $\Lambda_{QCD}$, not Higgs coupling. Iteration 123 measured how much of this bookkeeping matters downstream: 22 observables from atoms to stars, in 32 pure numbers, have rank 14, and 18 directions of input space are felt by none of them.

## 3. One mass variable: the Compton–Schwarzschild hyperbola

With $x = m/M_{Pl}$ and $M_{Pl} = \sqrt{\hbar c/G}$:

$$\frac{r_s}{l_{Pl}} = 2x, \qquad \frac{\bar\lambda_C}{l_{Pl}} = \frac{1}{x}, \qquad \alpha_G = \frac{G m^2}{\hbar c} = x^2, \qquad r_s\,\bar\lambda_C = 2\,l_{Pl}^2.$$

The gravitational length grows with mass and the quantum length shrinks; their product is fixed, so on log axes they are two mirror lines crossing at $x = 1/\sqrt2$. For a fermion, $m_f = y_f v/\sqrt2$ gives $\alpha_G = \tfrac12 y_f^2\,(v/M_{Pl})^2$ with $v/M_{Pl} = 2.02\times10^{-17}$: the Higgs coupling, the mass and the gravitational strength sit on one variable. This is a reduction of notation, not a unification. Models that tie the Higgs scale to gravity exist (for example the Higgs–dilaton model of Shaposhnikov and collaborators) and are not established.

## 4. Couplings run: look for a rule of running, not a common value

The couplings change with energy, $\mu\,dg_i/d\mu = \beta_i(g)$. In the Standard Model the three gauge couplings approach each other but do not meet at one point (figure, middle panel). If all couplings were functions of one running parameter, $g_i = f_i(\lambda)$, the chain rule gives Zimmermann's reduction equations,

$$\beta_i(g) = \beta_\lambda\,\frac{df_i}{d\lambda},$$

which are an exact, checkable condition: a reduction either solves them order by order in perturbation theory or it does not (Zimmermann 1985; Oehme and Zimmermann 1985).

## 5. One condition ties several couplings: Higgs criticality

If the Higgs potential is critical at the Planck scale, $\lambda_H(M_{Pl}) = \beta_{\lambda_H}(M_{Pl}) = 0$ (Froggatt and Nielsen 1995), then at one loop, keeping only the top Yukawa,

$$16\pi^2\beta_{\lambda_H}\big|_{\lambda_H=0} = -6y_t^4 + \tfrac38\bigl[2g_2^4 + (g_2^2+g_Y^2)^2\bigr] \;\Rightarrow\; y_t^{\text{crit}} = \Bigl[\tfrac{1}{16}\bigl(2g_2^4 + (g_2^2+g_Y^2)^2\bigr)\Bigr]^{1/4}.$$

On the iteration-134 profile the running top Yukawa at $M_{Pl}$ is 0.380 and this relation asks for 0.388. The full calculation (iteration 134) gives $\lambda_H(M_{Pl}) = -0.0106$ and $\beta = +0.00017$; criticality needs $M_t = 170.8$ GeV against the measured $172.57 \pm 0.29$ GeV. One condition would turn one input into an output, and the measured top mass misses it.

## 6. Interactions as one kernel

The static potentials share a radial kernel:

$$V(r) = s\,g\,Q_A Q_B\,\frac{e^{-\kappa r}}{r}.$$

| Interaction | Source | Sign and range |
| --- | --- | --- |
| gravity | mass (energy) | $s = -1$, $\kappa = 0$ |
| electromagnetism | charge | $s = \pm1$, $\kappa = 0$ |
| weak, Yukawa approximation | weak charge | $\kappa = m_W c/\hbar$ |
| strong, Cornell approximation | colour | $-a/r + b\,r$ (confinement needs the extra term) |

The sign is not a glitch: exchange of an even-spin field attracts like sources (gravity, spin 2), and odd spin repels them (electromagnetism, spin 1). The resemblance of potentials is not identity: electromagnetism is a vector field, gravity in general relativity is geometry, and gravity couples to energy and momentum, massless particles included. The double copy builds some gravitational amplitudes from gauge-theory amplitudes, schematically gauge ⊗ gauge → gravity with a dilaton and a two-form (Bern, Carrasco and Johansson 2010); it does not derive gravity from electromagnetism.

## 7. Families of seed functions to test

| Id | Mechanism |
| --- | --- |
| SEED-01 | powers of $\lambda$ |
| SEED-02 | exponentials $f_i = A_i e^{-B_i/\lambda}$: large hierarchies from moderate numbers, as $\Lambda_{QCD}$ |
| SEED-03 | one common energy scale |
| SEED-04 | renormalisation-group invariants |
| SEED-05 | a common critical point |
| SEED-06 | eigenvalues of one operator |
| SEED-07 | geometry and topology |
| SEED-08 | a discrete generating rule |
| SEED-09 | one scalar field |
| SEED-10 | combinations |

What the repository already says about them: short numerical formulas for mass ratios found nothing within 3σ with 95% recall on planted ones (F003), so SEED-01 with free exponents is already constrained; SEED-02 is real physics for one scale ($\Lambda_{QCD}$) but explains nothing if $A_i$, $B_i$ are fitted one constant at a time; SEED-05 is the Higgs criticality test above. The three places where the idea meets existing mathematics and measurement are the reduction of couplings, renormalisation-group invariants, and mechanisms that generate hierarchies of scale.

## 8. What would count

The aim is the smallest set of inputs that must be initialised so that the rest follow: a minimal implementation $\text{Universe} = \text{Execute}(K, \lambda)$ rather than one more constant. Whatever stays underivable after the refactoring is the real object of study. A seed counts when it passes the out-of-sample test of section 1 against controls written before the run; until then it is a framing.
