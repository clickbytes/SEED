# SM RGEs up to three loops: verbatim transcription from Buttazzo et al.

Source: D. Buttazzo, G. Degrassi, P.P. Giardino, G.F. Giudice, F. Sala, A. Salvio, A. Strumia,
"Investigating the near-criticality of the Higgs boson", arXiv:1307.3536 (CERN-PH-TH-2013-166),
Appendix B "SM RGE equations up to three loops", printed pp. 36-39 (PDF pages 36-39; printed page
number equals PDF page number for this file).

Conventions (as in the paper): ms-bar couplings, LHS is d(coupling^2)/d ln mu-bar^2 (or d lambda, d m^2, d yt^2 analogously).
g1^2 = 5 gY^2/3 (GUT normalisation). Variable names kept as in the paper: g1, g2, g3, yt, yb, ytau, lambda, m^2.
Loop factors are written as in the paper: 1/(4pi)^2 = one loop, 1/(4pi)^4 = two loops, 1/(4pi)^6 = three loops.
The paper writes the RGEs for the squared couplings (yt^2, yb^2, ytau^2). The paper says it writes numerically the
3-loop coefficients that involve zeta_3; no explicit zeta_3, pi or sqrt term appears in eqs (96)-(103) as printed,
so all 3-loop coefficients are decimals copied as printed.

Method: transcription from rendered page images, read visually term by term (pdftoppm, 260 dpi, then
strips), because text extraction (pdftotext) scrambles superscripts and fractions.

---

## Eq. (96), p. 36: d g1^2 (hypercharge, GUT normalisation)

```
dg1^2/d ln mu^2 =
  g1^4/(4pi)^2 [41/10]
+ g1^4/(4pi)^4 [44g3^2/5 + 27g2^2/10 + 199g1^2/50 - 17yt^2/10 - yb^2/2 - 3ytau^2/2]
+ g1^4/(4pi)^6 [yt^2(189yt^2/16 - 29g3^2/5 - 471g2^2/32 - 2827g1^2/800) + lambda(-9lambda/5 + 9g2^2/10 + 27g1^2/50) + 297g3^4/5 + 789g2^4/64 - 388613g1^4/24000 - 3g3^2g2^2/5 - 137g3^2g1^2/75 + 123g2^2g1^2/160]
```

Three-loop bracket (multiplies g1^4/(4pi)^6), verbatim:
`yt^2(189yt^2/16 - 29g3^2/5 - 471g2^2/32 - 2827g1^2/800) + lambda(-9lambda/5 + 9g2^2/10 + 27g1^2/50) + 297g3^4/5 + 789g2^4/64 - 388613g1^4/24000 - 3g3^2g2^2/5 - 137g3^2g1^2/75 + 123g2^2g1^2/160`

## Eq. (97), p. 36: d g2^2 (SU(2)_L)

```
dg2^2/d ln mu^2 =
  g2^4/(4pi)^2 [-19/6]
+ g2^4/(4pi)^4 [12g3^2 + 35g2^2/6 + 9g1^2/10 - 3yt^2/2 - 3yb^2/2 - ytau^2/2]
+ g2^4/(4pi)^6 [yt^2(147yt^2/16 - 7g3^2 - 729g2^2/32 - 593g1^2/160) + lambda(-3lambda + 3g2^2/2 + 3g1^2/10) + 81g3^4 + 324953g2^4/1728 - 5597g1^4/1600 + 39g3^2g2^2 - g3^2g1^2/5 + 873g2^2g1^2/160]
```

Three-loop bracket (multiplies g2^4/(4pi)^6), verbatim:
`yt^2(147yt^2/16 - 7g3^2 - 729g2^2/32 - 593g1^2/160) + lambda(-3lambda + 3g2^2/2 + 3g1^2/10) + 81g3^4 + 324953g2^4/1728 - 5597g1^4/1600 + 39g3^2g2^2 - g3^2g1^2/5 + 873g2^2g1^2/160`

## Eq. (98), p. 37: d g3^2 (SU(3)_c), including the pure-QCD 4-loop term

```
dg3^2/d ln mu^2 =
  g3^4/(4pi)^2 [-7]
+ g3^4/(4pi)^4 [-26g3^2 + 9g2^2/2 + 11g1^2/10 - 2yt^2 - 2yb^2]
+ g3^4/(4pi)^6 [yt^2(15yt^2 - 40g3^2 - 93g2^2/8 - 101g1^2/40) + 65g3^4/2 + 109g2^4/8 - 523g1^4/120 + 21g3^2g2^2 + 77g3^2g1^2/15 - 3g2^2g1^2/40]
+ g3^10/(4pi)^8 [-2472.28]
```

Three-loop bracket (multiplies g3^4/(4pi)^6), verbatim:
`yt^2(15yt^2 - 40g3^2 - 93g2^2/8 - 101g1^2/40) + 65g3^4/2 + 109g2^4/8 - 523g1^4/120 + 21g3^2g2^2 + 77g3^2g1^2/15 - 3g2^2g1^2/40`

Four-loop pure-QCD term (g3^10/(4pi)^8), verbatim: `[-2472.28]`

## Eq. (99), p. 37: d lambda

```
dlambda/d ln mu^2 =
  1/(4pi)^2 [lambda(12lambda + 6yt^2 + 6yb^2 + 2ytau^2 - 9g2^2/2 - 9g1^2/10) - 3yt^4 - 3yb^4 - ytau^4 + 9g2^4/16 + 27g1^4/400 + 9g2^2g1^2/40]
+ 1/(4pi)^4 [lambda^2(-156lambda - 72yt^2 - 72yb^2 - 24ytau^2 + 54g2^2 + 54g1^2/5) + lambda yt^2(-3yt^2/2 - 21yb^2 + 40g3^2 + 45g2^2/4 + 17g1^2/4) + lambda yb^2(-3yb^2/2 + 40g3^2 + 45g2^2/4 + 5g1^2/4) + lambda ytau^2(-ytau^2/2 + 15g2^2/4 + 15g1^2/4) + lambda(-73g2^4/16 + 1887g1^4/400 + 117g2^2g1^2/40) + yt^4(15yt^2 - 3yb^2 - 16g3^2 - 4g1^2/5) + yt^2(-9g2^4/8 - 171g1^4/200 + 63g2^2g1^2/20) + yb^4(-3yt^2 + 15yb^2 - 16g3^2 + 2g1^2/5) + yb^2(-9g2^4/8 + 9g1^4/40 + 27g2^2g1^2/20) + ytau^4(5ytau^2 - 6g1^2/5) + ytau^2(-3g2^4/8 - 9g1^4/8 + 33g2^2g1^2/20) + 305g2^6/32 - 3411g1^6/4000 - 289g2^4g1^2/160 - 1677g2^2g1^4/800]
+ 1/(4pi)^6 [lambda^3(6011.35lambda + 873yt^2 - 387.452g2^2 - 77.490g1^2) + lambda^2 yt^2(1768.26yt^2 + 160.77g3^2 - 359.539g2^2 - 63.869g1^2) + lambda^2(-790.28g2^4 - 185.532g1^4 - 316.64g2^2g1^2) + lambda yt^4(-223.382yt^2 - 662.866g3^2 - 5.470g2^2 - 21.015g1^2) + lambda yt^2(356.968g3^4 - 319.664g2^4 - 74.8599g1^4 + 15.1443g3^2g2^2 + 17.454g3^2g1^2 + 5.615g2^2g1^2) + lambda g2^4(-57.144g3^2 + 865.483g2^2 + 79.638g1^2) + lambda g1^4(-8.381g3^2 + 61.753g2^2 + 28.168g1^2) + yt^6(-243.149yt^2 + 250.494g3^2 + 74.138g2^2 + 33.930g1^2) + yt^4(-50.201g3^4 + 15.884g2^4 + 15.948g1^4 + 13.349g3^2g2^2 + 17.570g3^2g1^2 - 70.356g2^2g1^2) + yt^2g3^2(16.464g2^4 + 1.016g1^4 + 11.386g2^2g1^2) + yt^2g2^4(62.500g2^2 + 13.041g1^2) + yt^2g1^4(10.627g2^2 + 11.117g1^2) + g3^2(7.536g2^6 + 0.663g1^6 + 1.507g2^4g1^2 + 1.105g2^2g1^4) - 114.091g2^8 - 1.508g1^8 - 37.889g2^6g1^2 + 6.500g2^4g1^4 - 1.543g2^2g1^6]
```

Three-loop bracket (multiplies 1/(4pi)^6), verbatim:
`lambda^3(6011.35lambda + 873yt^2 - 387.452g2^2 - 77.490g1^2) + lambda^2 yt^2(1768.26yt^2 + 160.77g3^2 - 359.539g2^2 - 63.869g1^2) + lambda^2(-790.28g2^4 - 185.532g1^4 - 316.64g2^2g1^2) + lambda yt^4(-223.382yt^2 - 662.866g3^2 - 5.470g2^2 - 21.015g1^2) + lambda yt^2(356.968g3^4 - 319.664g2^4 - 74.8599g1^4 + 15.1443g3^2g2^2 + 17.454g3^2g1^2 + 5.615g2^2g1^2) + lambda g2^4(-57.144g3^2 + 865.483g2^2 + 79.638g1^2) + lambda g1^4(-8.381g3^2 + 61.753g2^2 + 28.168g1^2) + yt^6(-243.149yt^2 + 250.494g3^2 + 74.138g2^2 + 33.930g1^2) + yt^4(-50.201g3^4 + 15.884g2^4 + 15.948g1^4 + 13.349g3^2g2^2 + 17.570g3^2g1^2 - 70.356g2^2g1^2) + yt^2g3^2(16.464g2^4 + 1.016g1^4 + 11.386g2^2g1^2) + yt^2g2^4(62.500g2^2 + 13.041g1^2) + yt^2g1^4(10.627g2^2 + 11.117g1^2) + g3^2(7.536g2^6 + 0.663g1^6 + 1.507g2^4g1^2 + 1.105g2^2g1^4) - 114.091g2^8 - 1.508g1^8 - 37.889g2^6g1^2 + 6.500g2^4g1^4 - 1.543g2^2g1^6`

## Eq. (100), p. 38: d m^2 (one- and two-loop only, as requested)

```
dm^2/d ln mu^2 =
  m^2/(4pi)^2 [6lambda + 3yt^2 + 3yb^2 + ytau^2 - 9g2^2/4 - 9g1^2/20]
+ m^2/(4pi)^4 [lambda(-30lambda - 36yt^2 - 36yb^2 - 12ytau^2 + 36g2^2 + 36g1^2/5) + yt^2(-27yt^2/4 - 21yb^2/2 + 20g3^2 + 45g2^2/8 + 17g1^2/8) + yb^2(-27yb^2/4 + 20g3^2 + 45g2^2/8 + 5g1^2/8) + ytau^2(-9ytau^2/4 + 15g2^2/8 + 15g1^2/8) - 145g2^4/32 + 1671g1^4/800 + 9g2^2g1^2/16]
+ m^2/(4pi)^6 [ ... ]   (three-loop bracket present on p. 38 but NOT transcribed: outside the one-/two-loop-only scope)
```

## Eq. (101), p. 38: d yt^2

```
dyt^2/d ln mu^2 =
  yt^2/(4pi)^2 [9yt^2/2 + 3yb^2/2 + ytau^2 - 8g3^2 - 9g2^2/4 - 17g1^2/20]
+ yt^2/(4pi)^4 [yt^2(-12yt^2 - 11yb^2/4 - 9ytau^2/4 - 12lambda + 36g3^2 + 225g2^2/16 + 393g1^2/80) + yb^2(-yb^2/4 + 5ytau^2/4 + 4g3^2 + 99g2^2/16 + 7g1^2/80) + ytau^2(-9ytau^2/4 + 15g2^2/8 + 15g1^2/8) + 6lambda^2 - 108g3^4 - 23g2^4/4 + 1187g1^4/600 + 9g3^2g2^2 + 19g3^2g1^2/15 - 9g2^2g1^2/20]
+ yt^2/(4pi)^6 [yt^4(58.6028yt^2 + 198lambda - 157g3^2 - 1593g2^2/16 - 2437g1^2/80) + lambda yt^2(15lambda/4 + 16g3^2 - 135g2^2/2 - 127g1^2/10) + yt^2(363.764g3^4 + 16.990g2^4 - 24.422g1^4 + 48.370g3^2g2^2 + 18.074g3^2g1^2 + 34.829g2^2g1^2) + lambda^2(-36lambda + 45g2^2 + 9g1^2) + lambda(-171g2^4/16 - 1089g1^4/400 + 117g2^2g1^2/40) - 619.35g3^6 + 169.829g2^6 + 16.099g1^6 + 73.654g3^4g2^2 - 15.096g3^4g1^2 - 21.072g3^2g2^4 - 22.319g3^2g1^4 - (321/20)g3^2g2^2g1^2 - 4.743g2^4g1^2 - 4.442g2^2g1^4]
```

Three-loop bracket (multiplies yt^2/(4pi)^6), verbatim:
`yt^4(58.6028yt^2 + 198lambda - 157g3^2 - 1593g2^2/16 - 2437g1^2/80) + lambda yt^2(15lambda/4 + 16g3^2 - 135g2^2/2 - 127g1^2/10) + yt^2(363.764g3^4 + 16.990g2^4 - 24.422g1^4 + 48.370g3^2g2^2 + 18.074g3^2g1^2 + 34.829g2^2g1^2) + lambda^2(-36lambda + 45g2^2 + 9g1^2) + lambda(-171g2^4/16 - 1089g1^4/400 + 117g2^2g1^2/40) - 619.35g3^6 + 169.829g2^6 + 16.099g1^6 + 73.654g3^4g2^2 - 15.096g3^4g1^2 - 21.072g3^2g2^4 - 22.319g3^2g1^4 - (321/20)g3^2g2^2g1^2 - 4.743g2^4g1^2 - 4.442g2^2g1^4`

## Eq. (102), p. 39: d yb^2 (bottom Yukawa, up to two loops; paper's own statement)

```
dyb^2/d ln mu^2 =
  yb^2/(4pi)^2 [3yt^2/2 + 9yb^2/2 + ytau^2 - 8g3^2 - 9g2^2/4 - g1^2/4]
+ yb^2/(4pi)^4 [yt^2(-yt^2/4 - 11yb^2/4 + 5ytau^2/4 + 4g3^2 + 99g2^2/16 + 91g1^2/80) + yb^2(-12yb^2 - 9ytau^2/4 - 12lambda + 36g3^2 + 225g2^2/16 + 237g1^2/80) + ytau^2(-9ytau^2/4 + 15g2^2/8 + 15g1^2/8) + 6lambda^2 - 108g3^4 - 23g2^4/4 - 127g1^4/600 + 9g3^2g2^2 + 31g3^2g1^2/15 - 27g2^2g1^2/20]
```

## Eq. (103), p. 39: d ytau^2 (tau Yukawa, up to two loops; paper's own statement)

```
dytau^2/d ln mu^2 =
  ytau^2/(4pi)^2 [3yt^2 + 3yb^2 + 5ytau^2/2 - 9g2^2/4 - 9g1^2/4]
+ ytau^2/(4pi)^4 [6lambda^2 - 23g2^4/4 + 1371g1^4/200 + 27g2^2g1^2/20 + yt^2(-27yt^2/4 + 3yb^2/2 - 27ytau^2/4 + 20g3^2 + 45g2^2/8 + 17g1^2/8) + yb^2(-27yb^2/4 - 27ytau^2/4 + 20g3^2 + 45g2^2/8 + 5g1^2/8) + ytau^2(-3ytau^2 - 12lambda + 165g2^2/16 + 537g1^2/80)]
```

---

## Items not found / notes

- One- and two-loop RGEs for yb and ytau: FOUND, eqs (102) and (103), p. 39. The paper states they are
  included "in the one- and two-loop RG equations" (p. 15 and p. 36).
- Values of yb and ytau at mu = Mt used by the paper: NOT FOUND IN TEXT. The paper gives only the inputs
  for these couplings: the ms-bar b-quark mass m_b(m_b) = 4.2 GeV and the tau mass M_tau = 1.777 GeV (p. 15,
  end of Section 3, before Section 4). Table 3 (p. 13) lists lambda, yt, g2, gY, m only (no yb or ytau column).
  No numerical yb(Mt) or ytau(Mt) appears in the text.
- Eq. (100): the three-loop bracket (on p. 38) was not transcribed, per the one-/two-loop-only instruction.
- The four-loop pure-QCD term appears only in eq. (98).

## [UNSURE] marks

Count: 0.

## Self-check

Result: verified twice. Each equation was re-rendered at 320 dpi (independent band boundaries) and compared term
by term with the transcription above. Eqs (96), (97), (98), (99), (100 1- and 2-loop), (101), (102), (103) all
match, with no differences found. Eq (100) 3-loop bracket was not compared (not transcribed).

extracted via: pdftotext -layout (locating equations and page numbers) + pdftoppm 260 dpi page renders, cropped into horizontal strips and read visually term by term; self-check by re-rendering the same pages at 320 dpi and re-reading each equation.
