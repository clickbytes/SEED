# Iteration 161 (2026-12-07): S3, the neutrino rows against NuFIT 6.0. Outcome lines, closed by citation

Probe 200. Node S3 of [`plan-graph.md`](../plan-graph.md). This is a comparison of sealed rows with a published global fit, so there is no run. Report: [`iter-161-report.md`](iter-161-report.md).

## 1. The question

Rows E6, E7 and E8 of [`predictions.md`](../predictions.md) predict the leptonic CP phase δ and the octant of θ23:
- E6 and E7: Criado and Feruglio 2018, one modulus τ;
- E8: Okada et al. 2021, one modulus τ with leptogenesis.

Iteration 151 compared them with JUNO's θ12 and DESI's bound on the sum of masses, but not with δ and θ23. Where do they stand against the latest global fit?

## 2. What was read

Esteban, Gonzalez-Garcia, Maltoni, Martinez-Soler, Pinheiro and Schwetz, "NuFit-6.0", arXiv 2410.05380 (v2, JHEP 12 (2024) 216). The table and sections 2, 3.1 to 3.3 and 4 to 6 were read verbatim at agent level; appendices B and C were not read.

The paper gives two analyses:
- "IC19 w/o SK-atm";
- "IC24 with SK atmospheric data", which adds the Super-Kamiokande atmospheric neutrinos.

Table 1, best fit ± 1σ and 3σ range:

| | IC19 NO | IC19 IO | IC24 NO | IC24 IO |
|---|---|---|---|---|
| sin²θ23 | 0.561 −0.015 +0.012; 0.430 to 0.596 | 0.562 −0.015 +0.012; 0.437 to 0.597 | 0.470 −0.013 +0.017; 0.435 to 0.585 | 0.550 −0.015 +0.012; 0.440 to 0.584 |
| δ (°) | 177 −20 +19; 96 to 422 | 285 −28 +25; 201 to 348 | 212 −41 +26; 124 to 364 | 274 −25 +22; 201 to 335 |
| sin²θ12 | 0.307 −0.011 +0.012 | 0.308 | 0.308 | 0.308 |

- **Ordering.** "Δχ²IO,NO = −0.6 (6.1)" for IC19 (IC24). Without the atmospheric data both orderings fit "almost equally good". With them, normal ordering is preferred by Δχ² = 6.1.
- **Octant.** "the local minimum in the other octant always has Δχ²<4", with minima "around sin²θ23≈0.56 and 0.47".
- **δ ranges.** The 3σ ranges wrap through 360°: 422 is 62°, 364 is 4°.
- **Shape of the profiles.** The profiles are not Gaussian: "for NO a more complicated structure in the (δCP, sin²θ23) plane, with several local minima". So distances below are given as "inside 1σ" or "inside 3σ" where the Gaussian number would mislead.

## 3. The rows against the fit

| row | prediction | IC19 (without SK atmospheric) | IC24 (with SK atmospheric) |
|---|---|---|---|
| E6 (inverted ordering) | δ = 1.529π = 275° | −0.35σ | on the best fit (+0.05σ) |
| | sin²θ23 = 0.577 | +1.25σ | +2.25σ, inside the 3σ range (to 0.584) |
| | ordering IO | best fit (Δχ² −0.6 against NO) | disfavoured, Δχ² 6.1 |
| E7 (normal ordering) | δ = 1.438π = 259° | outside 1σ (157° to 196°), inside 3σ | +1.8σ, inside 3σ |
| | sin²θ23 = 0.459 (first octant) | in the other-octant minimum (Δχ² < 4), inside 3σ | −0.85σ |
| E8 (normal ordering) | δ in [5°, 40°] or [320°, 355°] | both windows outside 1σ, inside 3σ (to 62°) | [320°, 355°] outside 1σ, inside 3σ; **[5°, 40°] outside the 3σ range (which ends at 4°)** |

- **θ12.** E6's sin²θ12 = 0.304 and E7's 0.306 are −0.36σ and −0.18σ from 0.308, consistent, as with JUNO (iteration 151).
- **Not read.** The 2σ status of E8's windows is shown only in figure 7, which was not read.

## 4. Reading

- **No row is killed.** Each row's own kill line needs an established result: the ordering established, or δ established outside the windows. The fit establishes neither.
- **E6 matches the inverted-ordering fit in δ almost exactly.** Its θ23 is high by 1.3 to 2.3σ, and its ordering is disfavoured by Δχ² 6.1 once the atmospheric data are added.
- **E7 matches the fit with the atmospheric data** in θ23 (first octant, −0.85σ) and lies within 1.8σ in δ.
- **E8 has lost ground.** Its first window is outside the 3σ range of the fit with the atmospheric data, and its second is outside 1σ in both. The best case of iteration 155 counted "δ inside one window of E8" (+2.99 bits). That now needs δ in [320°, 355°], a region outside 1σ of today's fit.
- **The two analyses differ by more than the rows do.** Whether the Super-Kamiokande atmospheric data are included moves the normal-ordering best fit from 177° to 212° and θ23 from the second octant to the first. The decisive data are JUNO (ordering), DUNE and Hyper-K (δ, octant): node W4.

## 5. Limits

- One reader, one global fit. Other global fits and the joint T2K–NOvA analysis were not read.
- The figure with the two-dimensional regions was not read, so the 2σ status of the windows is open.
