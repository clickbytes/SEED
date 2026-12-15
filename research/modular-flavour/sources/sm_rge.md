# SM RGEs, matching values and near-criticality numbers (verbatim extraction)

Sources:
- **Paper A**: D. Buttazzo, G. Degrassi, P.P. Giardino, G.F. Giudice, F. Sala, A. Salvio, A. Strumia, "Investigating the near-criticality of the Higgs boson", arXiv:1307.3536 (CERN-PH-TH-2013-166).
- **Paper B**: G. Degrassi, S. Di Vita, J. Elias-Miro, J.R. Espinosa, G.F. Giudice, G. Isidori, A. Strumia, "Higgs mass and vacuum stability in the Standard Model at NNLO", arXiv:1205.6497v2.

Page convention: Paper A, PDF page = printed page. Paper B, PDF page = printed page + 1; Paper B pages below are PDF pages and are labelled "PDF p.N".

Transcription convention: equations were read from page renders (pdftoppm), not from the text layer alone. Notation is as printed (ms-bar, mu-bar = MS-bar scale). Where a term is outside the requested one- and two-loop scope it is marked `[NOT TRANSCRIBED: ...]` with its location; it is present in the paper but not copied here.

---

## 1. Conventions

### 1.1 Higgs potential and the normalisation of lambda

- Paper A, eq. (6), p.6 (text layer): `V0 = − m0²/2 |H0|² + λ0 |H0|⁴ .`
- Paper A, eq. (7), p.6 (text layer): `H0 = ( χ ; (v0 + h + i η)/√2 )`, with `h` the physical Higgs field and `η`, `χ` the neutral and charged would-be Goldstones.
- Paper A, Sec. 3.1, eq. (55) context, p.13 (render): `defined by writing the SM potential as V = − ½ m²|H|² + λ|H|⁴`
- Paper A, Sec. 3.1, p.13 (render): `For the Higgs quartic coupling, defined by writing the SM potential as V = −½m²|H|² + λ|H|⁴, we find`
- Paper B, eq. (4), PDF p.4 (text layer): `V = −m²|H|² + λ|H|⁴`, `H = ( G+ ; (v + h + i G0)/√2 )`. Note: Paper B's mass term has no ½.

So in both papers λ multiplies |H|⁴ with no ½ in front.

### 1.2 Gauge normalisation

- Paper A, App. B.1, p.36 (render): `RGE for the hypercharge gauge coupling in GUT normalisation (g1² = 5gY²/3):`
- Paper A, Fig. 1 caption, p.16 (render): `Renormalisation of the SM gauge couplings g1 = √(5/3) gY, g2, g3`
- Paper B, Fig. 1 caption, PDF p.3 (render): `SM RG evolution of the gauge couplings g1 = √(5/3) g′, g2 = g, g3 = gs`

### 1.3 Derivative and loop factors

- Paper A, App. B, p.36 (render): `We list here the known results for the renormalisation group equations up to 3 loop order for the sizeable SM couplings, g1, g2, g3, yt and λ in the MS-bar scheme.`
- Paper A, App. B, p.36-38: every RGE is written as `d(θ)/d ln μ̄²` (derivative with respect to ln of the MS-bar scale **squared**). Loop orders are written as explicit factors `1/(4π)²` (one loop), `1/(4π)⁴` (two loops), `1/(4π)⁶` (three loops), `1/(4π)⁸` (four loops, pure QCD in eq. 98 only).
- Paper A, eqs. (96)-(101): the left-hand sides are `dg1²`, `dg2²`, `dg3²`, `dyt²` (squared couplings) and `dλ` (λ itself, not squared).
- Paper A, Fig. 2 caption, p.18 (render): `The Higgs quartic β-function is shown in units of its top contribution, βλ (top contribution) = −3yt⁴/8π² (right).`
- Derived, not stated in the paper: since `d/d ln μ̄ = 2 d/d ln μ̄²`, a `d/d ln μ̄` beta function is twice the printed right-hand side for the squared gauge and Yukawa couplings. The paper does not write `d/d ln μ` anywhere in App. B.
- Paper B, eq. (50), PDF p.14 (text layer): `βλ = d λ(μ) / d ln μ` (derivative with respect to ln μ, not ln μ²).

---

## 2. Paper A, Appendix B: RGEs, one loop and two loops (verbatim)

Three-loop and four-loop terms are not transcribed (outside the requested scope). Each is marked.

### 2.1 Hypercharge, g1 (Paper A, eq. 96, App. B.1, p.36)

Exact text:

```
dg1²/d ln μ̄²  =  g1⁴/(4π)² [ 41/10 ]
              + g1⁴/(4π)⁴ [ 44g3²/5 + 27g2²/10 + 199g1²/50 − 17yt²/10 − yb²/2 − 3yτ²/2 ]
              + g1⁴/(4π)⁶ [ NOT TRANSCRIBED: three-loop bracket, eq. (96) ]
```

### 2.2 SU(2)_L, g2 (Paper A, eq. 97, App. B.1, p.36)

```
dg2²/d ln μ̄²  =  g2⁴/(4π)² [ −19/6 ]
              + g2⁴/(4π)⁴ [ 12g3² + 35g2²/6 + 9g1²/10 − 3yt²/2 − 3yb²/2 − yτ²/2 ]
              + g2⁴/(4π)⁶ [ NOT TRANSCRIBED: three-loop bracket, eq. (97) ]
```

### 2.3 Strong, g3 (Paper A, eq. 98, App. B.1, p.37)

```
dg3²/d ln μ̄²  =  g3⁴/(4π)² [ −7 ]
              + g3⁴/(4π)⁴ [ −26g3² + 9g2²/2 + 11g1²/10 − 2yt² − 2yb² ]
              + g3⁴/(4π)⁶ [ NOT TRANSCRIBED: three-loop bracket, eq. (98) ]
              + g3¹⁰/(4π)⁸ [ NOT TRANSCRIBED: four-loop pure-QCD term, eq. (98) ]
```

### 2.4 Top Yukawa, yt (Paper A, eq. 101, App. B.4, p.38)

Exact text (equation is for `dyt²`, not `dyt`):

```
dyt²/d ln μ̄²  =  yt²/(4π)² [ 9yt²/2 + 3yb²/2 + yτ² − 8g3² − 9g2²/4 − 17g1²/20 ]
              + yt²/(4π)⁴ [ yt²(−12yt² − 11yb²/4 − 9yτ²/4 − 12λ + 36g3² + 225g2²/16 + 393g1²/80)
                          + yb²(−yb²/4 + 5yτ²/4 + 4g3² + 99g2²/16 + 7g1²/80)
                          + yτ²(−9yτ²/4 + 15g2²/8 + 15g1²/8)
                          + 6λ² − 108g3⁴ − 23g2⁴/4 + 1187g1⁴/600 + 9g3²g2² + 19g3²g1²/15 − 9g2²g1²/20 ]
              + yt²/(4π)⁶ [ NOT TRANSCRIBED: three-loop bracket, eq. (101) ]
```

### 2.5 Higgs quartic, λ (Paper A, eq. 99, App. B.2, p.37)

Exact text (equation is for `dλ`, not `dλ²`):

```
dλ/d ln μ̄²  =  1/(4π)² [ λ(12λ + 6yt² + 6yb² + 2yτ² − 9g2²/2 − 9g1²/10) − 3yt⁴ − 3yb⁴ − yτ⁴
                          + 9g2⁴/16 + 27g1⁴/400 + 9g2²g1²/40 ]
            + 1/(4π)⁴ [ λ²(−156λ − 72yt² − 72yb² − 24yτ² + 54g2² + 54g1²/5)
                      + λyt²(−3yt²/2 − 21yb² + 40g3² + 45g2²/4 + 17g1²/4)
                      + λyb²(−3yb²/2 + 40g3² + 45g2²/4 + 5g1²/4)
                      + λyτ²(−yτ²/2 + 15g2²/4 + 15g1²/4)
                      + λ(−73g2⁴/16 + 1887g1⁴/400 + 117g2²g1²/40)
                      + yt⁴(15yt² − 3yb² − 16g3² − 4g1²/5)
                      + yt²(−9g2⁴/8 − 171g1⁴/200 + 63g2²g1²/20)
                      + yb⁴(−3yt² + 15yb² − 16g3² + 2g1²/5)
                      + yb²(−9g2⁴/8 + 9g1⁴/40 + 27g2²g1²/20)
                      + yτ⁴(5yτ² − 6g1²/5)
                      + yτ²(−3g2⁴/8 − 9g1⁴/8 + 33g2²g1²/20)
                      + 305g2⁶/32 − 3411g1⁶/4000 − 289g2⁴g1²/160 − 1677g2²g1⁴/800 ]
            + 1/(4π)⁶ [ NOT TRANSCRIBED: three-loop bracket, eq. (99) ]
```

### 2.6 Higgs mass term (not requested; located only)

Paper A, eq. (100), App. B.3, p.38: `dm²/d ln μ̄²`. Not transcribed (outside the g1, g2, g3, yt, λ list).

---

## 3. Paper A: values at the top pole mass, mu-bar = Mt (weak-scale matching)

### 3.1 Input values (Paper A, Table 2, p.6, text layer)

```
MW       = 80.384 ± 0.014 GeV       Pole mass of the W boson         [88]
MZ       = 91.1876 ± 0.0021 GeV     Pole mass of the Z boson         [89]
Mh       = 125.15 ± 0.24 GeV        Pole mass of the higgs           [3]
Mt       = 173.34 ± 0.76 ± 0.3 GeV  Pole mass of the top quark       [90]
(√2 Gμ)^(-1/2) = 246.21971 ± 0.00006 GeV   Fermi constant           [91]
α3(MZ)   = 0.1184 ± 0.0007          strong SU(3)c coupling, 5 flavours [92]
```

Paper A, Table 2 caption, p.6: `The pole top mass, Mt, is a naive average of TeVatron, CMS, ATLAS measurements ... we quantify as ±0.3 GeV.`

### 3.2 Matching values at mu-bar = Mt (Paper A, Sec. 3, p.13-15)

Paper A, eq. (55), p.13 (render), lambda:
```
λ(μ̄ = Mt) = 0.12604 + 0.00206 (Mh/GeV − 125.15) − 0.00004 (Mt/GeV − 173.34) ± 0.00030_th
```

Paper A, eq. (56), p.14 (render), m:
```
m(μ̄ = Mt)/GeV = 131.55 + 0.94 (Mh/GeV − 125.15) + 0.17 (Mt/GeV − 173.34) ± 0.15_th
```

Paper A, eq. (57), p.14 (render), yt:
```
yt(μ̄ = Mt) = 0.93690 + 0.00556 (Mt/GeV − 173.34) − 0.00042 (α3(MZ) − 0.1184)/0.0007 ± 0.00050_th
```

Paper A, eq. (58), p.14 (render), g2:
```
g2(μ̄ = Mt) = 0.64779 + 0.00004 (Mt/GeV − 173.34) + 0.00011 (MW − 80.384 GeV)/(0.014 GeV)
```

Paper A, eq. (59), p.14 (render), gY (not g1):
```
gY(μ̄ = Mt) = 0.35830 + 0.00011 (Mt/GeV − 173.34) − 0.00020 (MW − 80.384 GeV)/(0.014 GeV)
```
g1 at Mt: explicit formula NOT FOUND IN TEXT. The paper gives gY (eq. 59) and g1 = √(5/3) gY (Fig. 1 caption, p.16).

Paper A, eq. (60), p.15 (render), g3:
```
g3(μ̄ = Mt) = 1.1666 + 0.00314 (α3(MZ) − 0.1184)/0.0007 − 0.00046 (Mt/GeV − 173.34)
```

Paper A, Table 3, p.13 (render), NNLO row, values at μ̄ = Mt for central inputs:
```
NNLO:  λ = 0.12604   yt = 0.94018   g2 = 0.64779   gY = 0.35830   m/GeV = 131.55
```
(Table 3 also has LO and NLO rows: LO λ=0.12917, yt=0.99561, g2=0.65294, gY=0.34972, m=125.15; NLO λ=0.12774, yt=0.95113, g2=0.64754, gY=0.35940, m=132.37.)

Paper A, Sec. 3.3, p.14 (render), on the yt difference: `The central value differs from the NNLO value in table 3 because we include here also the NNNLO (3 loop) pure QCD effect [78–80]. The central value would shift to 0.93446 if the estimated 4-loop QCD correction of [81] were added.`

---

## 4. Paper A: Planck scale, stability bound and critical top mass

### 4.1 Couplings at the Planck scale (Paper A, eqs. 61a-61f, p.16, render)

Paper A text, p.16 (text layer): `Planck mass, we find the following values of the SM parameters:`

```
g1(M_Pl) = 0.6154 + 0.0003 (Mt/GeV − 173.34) − 0.0006 (MW − 80.384 GeV)/(0.014 GeV)        (61a)
g2(M_Pl) = 0.5055                                                                           (61b)
g3(M_Pl) = 0.4873 + 0.0002 (α3(MZ) − 0.1184)/0.0007                                          (61c)
yt(M_Pl) = 0.3825 + 0.0051 (Mt/GeV − 173.34) − 0.0021 (α3(MZ) − 0.1184)/0.0007              (61d)
λ(M_Pl)  = −0.0143 − 0.0066 (Mt/GeV − 173.34) + 0.0018 (α3(MZ) − 0.1184)/0.0007
           + 0.0029 (Mh/GeV − 125.15)                                                        (61e)
m(M_Pl)  = 129.4 GeV + 1.6 GeV (Mh/GeV − 125.15) − 0.25 GeV (Mt/GeV − 173.34)
           + 0.05 GeV (α3(MZ) − 0.1184)/0.0007                                               (61f)
```

Note: the constant term of eq. (61e), −0.0143, is the value at Mt = 173.34 GeV, α3 = 0.1184, Mh = 125.15 GeV.

### 4.2 Planck mass used (Paper A, Fig. 2 caption, p.18, render)

`The grey shadings cover values of the RG scale above the Planck mass M_Pl ≈ 1.2 × 10^19 GeV, and above the reduced Planck mass M̄_Pl = M_Pl/√(8π).`

Numerical M̄_Pl: only the symbolic relation is given.

### 4.3 Lambda zero crossing and beta function (Paper A, text)

- p.17, Sec. 4.1 (text layer): `It decreases with energy crossing λ = 0 at a scale of about 10^10 GeV, see fig. 2 (upper left).`
- p.17, Sec. 4.1 (text layer): `Another important feature of the RG evolution of λ is the slowing down of the running at high energy. As shown in fig. 2 (upper right), the corresponding Higgs quartic β-function vanishes at a scale of about 10^17–10^18 GeV.`
- p.22, Sec. 5.1 (text layer): `Present data suggest that an exact zero of λ is reached at scales of about 10^10–10^12 GeV, see eq (67), well below the Planck mass.`
- p.20, Sec. 4.2 (text layer): `The alternative definition of the instability scale, as the scale Λλ at which the running coupling λ vanishes, is scheme-dependent. In the MS-bar scheme we find Λλ ≈ 2ΛV.`
- p.28, Fig. 6 caption (text layer; conditional assumption, not a computed value): `The green region is simple thanks to the fact that β(λ) = 0 at MPl.`

Numerical β_λ(M_Pl): NOT FOUND IN TEXT (Paper A gives only the qualitative statements above and the curves in Fig. 2, p.18).

### 4.4 Stability bound and critical top mass (Paper A, Sec. 4.2, p.19-20, render)

Paper A, eq. (64), p.19 (render):
```
Mh > 129.6 GeV + 2.0 (Mt − 173.34 GeV) − 0.5 GeV (α3(MZ) − 0.1184)/0.0007 ± 0.3 GeV
```
Quoted text, p.19: `The quoted uncertainty comes only from higher order perturbative corrections.`

Paper A, eq. (65), p.20 (render):
```
Mh > (129.6 ± 1.5) GeV      (stability condition).
```
Text, p.20: `From this result we conclude that vacuum stability of the SM up to the Planck scale is excluded at 2.8σ (99.8% C.L. one-sided).`

Paper A, eq. (66), p.20 (render), critical top mass:
```
Mt < (171.53 ± 0.15 ± 0.23_α3 ± 0.15_Mh) GeV = (171.53 ± 0.42) GeV.
```

Paper A, eq. (67), p.20 (render), instability scale:
```
log10(ΛV/GeV) = 9.5 + 0.7 (Mh/GeV − 125.15) − 1.0 (Mt/GeV − 173.34) + 0.3 (α3(MZ) − 0.1184)/0.0007
```
Text, p.20: `ΛV ≡ (maxh Veff(h))^(1/4)`; `In the Landau gauge we find ΛI ≈ 13ΛV around the observed values of the SM parameters.`

---

## 5. Paper B (arXiv:1205.6497) items used as cross-check

Paper B, eq. (2), PDF p.3 (render), stability condition:
```
Mh [GeV] > 129.4 + 1.4 (Mt [GeV] − 173.1)/0.7 − 0.5 (αs(MZ) − 0.1184)/0.0007 ± 1.0_th.
```
Paper B, eq. (3), PDF p.3 (render):
```
Mh > 129.4 ± 1.8 GeV.
```
Paper B, eq. (4), PDF p.4 (text layer): see Sec. 1.1 above.

Paper B, eq. (64), PDF p.20 (printed p.19) (render), Planck-scale lambda:
```
λ(M_Pl) = −0.0129 + 0.0028 (Mh/GeV − 125.5) ± 0.0047_Mt ± 0.0018_αs ± 0.0028_th,
```
where the uncertainties refer to the present 1σ errors in Mt and αs, and to the theoretical error.

Paper B, Sec. 4.1, PDF p.20 (text layer): `For Mh in the range preferred by LHC, λ(MPl) = 0 can be obtained only if Mt is ≈ 2 GeV below its present central value (i.e. Mt ≤ 171 GeV).`

Paper B, Sec. 4.1, PDF p.21 (text layer), beta-function zero: `For instance, for Mt = 171.0 GeV and Mh = 125 GeV, both λ and βλ simultaneously vanish when they are evaluated at a scale equal to 3 × 10^17 GeV.`

Paper B, numerical M_Pl value: NOT FOUND IN TEXT.
Paper B, numerical βλ(M_Pl) value: NOT FOUND IN TEXT (only the 3 × 10^17 GeV scale statement above).

---

## 6. Items not in text

| Item | Paper | Status |
|---|---|---|
| Numerical β_λ(M_Pl) | A | NOT FOUND IN TEXT (qualitative only, p.17; curves in Fig. 2, p.18) |
| Numerical β_λ(M_Pl) | B | NOT FOUND IN TEXT (scale 3 × 10^17 GeV statement only, PDF p.21) |
| Numerical M_Pl | B | NOT FOUND IN TEXT |
| Numerical reduced M̄_Pl | A | NOT FOUND IN TEXT (only symbolic M_Pl/√(8π), p.18) |
| Explicit g1(μ̄ = Mt) formula | A | NOT FOUND IN TEXT (gY is eq. 59; g1 = √(5/3) gY, p.16) |
| Three-loop and four-loop RGE terms | A | Present in eqs. (96)-(101); not transcribed (outside requested scope) |
| Paper B RGE coefficients | B | Not transcribed; Paper A App. B used as the RGE source |

---

extracted via: curl of arxiv.org/pdf/1307.3536 and arxiv.org/pdf/1205.6497 into the scratchpad rge directory; pdftotext -layout and per-page pdftotext for locating; pdftoppm page renders (110 dpi full pages, 220 dpi crops for eqs. 96-101) read visually for every equation; numeric values in eqs. 55-67 and Paper B eqs. (2)-(4), (50), (64) checked against the rendered pages.
