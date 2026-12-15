# Independent check of modular_benchmarks.md

Method: both PDFs re-downloaded from arXiv (2012.13390, 1812.02158) into /tmp/claude-1000/s/863136150263/scratchpad/bench2/ and re-extracted with pdftotext -layout. Table 3 of 2012.13390 (p. 11) was rendered at 300 dpi and read visually because its text layer was garbled. Table 6 and Table 7 of 2012.13390 and eqs. (3.7), (3.11), (3.12) of 1812.02158 had clean text layers and were read from the text.

Scope: the fields requested (tau best fit, neutrino coupling ratios, sin^2 theta12/13/23, delta_CP/pi, charged-lepton model label with e^c weights) for the five models C-kY2, C-kY4, D-W1, D-W2, D-W3. Other numbers in the file were spot-checked and also agree with the paper, but they are not counted below.

## Field-by-field

| Model | Field | Paper value | File value | Status |
|---|---|---|---|---|
| C-kY2 | tau | 0.48 + 0.873 i (eq. 3.7) | Re 0.48, Im 0.873 | MATCH |
| C-kY2 | coupling ratios | single coupling g, no ratios | none (single coupling) | MATCH |
| C-kY2 | sin^2 theta12 | 0.3252 | 0.3252 | MATCH |
| C-kY2 | sin^2 theta13 | 0.1655 | 0.1655 | MATCH |
| C-kY2 | sin^2 theta23 | 0.4213 | 0.4213 | MATCH |
| C-kY2 | delta_CP/pi | 1.498 | 1.498 | MATCH |
| C-kY2 | charged-lepton label / e^c weights | not given (charged-lepton matrix assumed diagonal, Sec. 3) | NOT FOUND | NOT FOUND |
| C-kY4 | tau | fixed at i (Sec. 3.3, not fitted) | fixed at i | MATCH |
| C-kY4 | coupling ratios | g2/g1 = -0.2205 - 0.1576 i; g3/g1 = 0.0246 - 0.0421 i (eq. 3.11) | same | MATCH |
| C-kY4 | sin^2 theta12 | 0.2824 | 0.2824 | MATCH |
| C-kY4 | sin^2 theta13 | 0.02136 | 0.02136 | MATCH |
| C-kY4 | sin^2 theta23 | 0.5504 | 0.5504 | MATCH |
| C-kY4 | delta_CP/pi | 1.315 | 1.315 | MATCH |
| C-kY4 | charged-lepton label / e^c weights | neutrino fit assumes diagonal charged-lepton matrix; E^c option (rho_Ec = rho_L, weight 4) is only an alternative, Sec. 3.3 | NOT FOUND (main fit) | NOT FOUND |
| D-W1 | tau | Re 0.05389, Im 2.66993 (Table 7) | same | MATCH |
| D-W1 | coupling ratios | one coupling g_nu (Table 3, W1) | none | MATCH |
| D-W1 | sin^2 theta12 | 0.33989 | 0.33989 | MATCH |
| D-W1 | sin^2 theta13 | 0.02244 | 0.02244 | MATCH |
| D-W1 | sin^2 theta23 | 0.53179 | 0.53179 | MATCH |
| D-W1 | delta_CP/pi | 1.11139 | 1.11139 | MATCH |
| D-W1 | charged-lepton label / e^c weights | D1, (l1,l2,l3) = (1,2,2), k' = (4,6,8) (Table 6) | D1, (1,2,2), (4,6,8) | MATCH |
| D-W2 | tau | Re 0.06026, Im 1.01109 | same | MATCH |
| D-W2 | coupling ratios | g2/g1 = 14.03290; g3/g1 = 1.14817 | same | MATCH |
| D-W2 | sin^2 theta12 | 0.30933 | 0.30933 | MATCH |
| D-W2 | sin^2 theta13 | 0.02242 | 0.02242 | MATCH |
| D-W2 | sin^2 theta23 | 0.52707 | 0.52707 | MATCH |
| D-W2 | delta_CP/pi | 1.09701 | 1.09701 | MATCH |
| D-W2 | charged-lepton label / e^c weights | D2, (0,2,1), k' = (2,2,2) | D2, (0,2,1), (2,2,2) | MATCH |
| D-W3 | tau | Re 0.01908, Im 1.02906 | same | MATCH |
| D-W3 | coupling ratios | g2/g1 = -0.30519; g3/g1 = 7.97382 | same | MATCH |
| D-W3 | sin^2 theta12 | 0.30895 | 0.30895 | MATCH |
| D-W3 | sin^2 theta13 | 0.02234 | 0.02234 | MATCH |
| D-W3 | sin^2 theta23 | 0.55798 | 0.55798 | MATCH |
| D-W3 | delta_CP/pi | 1.24021 | 1.24021 | MATCH |
| D-W3 | charged-lepton label / e^c weights | D3, (0,1,2), k' = (2,4,4) | D3, (0,1,2), (2,4,4) | MATCH |

Counts: 33 MATCH, 0 MISMATCH, 2 NOT FOUND (the two C-model e^c fields).

## Mismatches

None in the requested fields.

## Side notes (not counted)

- C-kY4 e^c text in the file cites "Sec. 3.2 (p. 10-11)" for the E^c alternative. In arXiv:1812.02158 that passage sits under Sec. 3.3 ("The case of residual symmetries"), not Sec. 3.2. The content is correct; only the section label is wrong.
- Table 3 of 2012.13390 was checked visually for W1, W2, W3: coupling counts (1, 3, 3), the Weinberg weights (2, 4, 6), the forms (Y3^(2); Y3^(4), Y1^(4), Y1'^(4); Y3I^(6), Y3II^(6), Y1^(6)) and the permutation matrices all agree with the file.
- Other spot-checked numbers agreed: D-W1..W3 masses m1..m3 and m_bb, Delta m^2 ratios, alpha21/alpha31, charged-lepton parameters and tau; C-kY2 Delta m^2, m_i, sum m_i and overall factor 0.006339 eV; C-kY4 r, Delta m^2, m_i, sum m_i, |<m>| and 2v_u^2 g1/Lambda = 0.005104 eV.
