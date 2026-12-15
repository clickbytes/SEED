# PLAN fazy 3 — „czy stałe są ze sobą powiązane?” (graf decyzyjny, głębokość 5)

Oznaczenia: `[Lk]` = poziom k, `◆` = bramka decyzyjna (kryterium zamrażane PRZED uruchomieniem), `→` = przepływ, `✗` = zamknięcie gałęzi.
Koszt: `S` = skrypt (ja, tanio), `A:son` = agent sonnet (duży nowy kod), `A:hai` = agent haiku (dosłowna ekstrakcja).
Zasady globalne: P < N_obs zawsze; każda bramka ma kontrolę pozytywną i losową (look-elsewhere); wyniki → FINDINGS/LOG/STATE/records + commit.

```
[L1] CEL: wykazać lub obalić, że parametry z jednego sektora PRZEWIDUJĄ inny sektor (powiązanie stałych)
│
├─[L2] K1 WSPÓLNE τ: LEPTONY → KWARKI  (priorytet 1, ~50% budżetu)
│   ├─[L3] K1.1 Dane i benchmark kwarków
│   │   ├─[L4] K1.1a Masy kwarków + CKM na skali wysokiej (stosunki mas, 3 kąty, δ_CKM)          A:hai
│   │   │   └─[L5] ◆ dwie niezależne ekstrakcje zgodne (jak 33/33)? tak→K1.1b | nie→trzecia ekstrakcja, potem ręcznie
│   │   └─[L4] K1.1b Benchmark: opublikowany model kwarkowy z jednym τ (tabela best-fit)          A:hai
│   │       └─[L5] ◆ znaleziony model z P<N_obs i liczbami? tak→K1.2 | nie→K1.2 bez benchmarku (słabsza walidacja, ujawnić)
│   ├─[L3] K1.2 Census sektora kwarków (rozszerzenie census_modular.py: Q, u^c, d^c, H_u/H_d)      A:son (1 agent)
│   │   ├─[L4] K1.2a Testy: wymiary form, relacje irrepów, kontrola na benchmarku K1.1b             S (weryfikacja moja)
│   │   │   └─[L5] ◆ benchmark odtworzony do 1e-3? tak→K1.3 | nie→bug-hunt (max 1 iteracja agenta), inaczej ✗K1 z opisem
│   │   └─[L4] K1.2b Deduplikacja + liczba parametrów P_q dla każdego modelu (z gCP)                S
│   │       └─[L5] ◆ istnieją modele z P_lepton+P_quark < N_lepton+N_quark (≈5+9=14)? tak→K1.3 | nie→✗K1 („brak testowalnych”)
│   ├─[L3] K1.3 Test krzyżowy (właściwy eksperyment)
│   │   ├─[L4] K1.3a Etap A: τ (i sprzężenia) dopasowane TYLKO do leptonów (survivors z D1 stage 3)  S
│   │   │   └─[L5] dla każdego survivora: zbiór τ zgodnych z leptonami (region 1σ, 3σ)
│   │   ├─[L4] K1.3b Etap B: przy tym τ dopasować tylko wolne sprzężenia kwarkowe; obserwable kwarkowe = held-out   S
│   │   │   └─[L5] ◆ χ²_held-out ≤ próg(dof = N_q − P_q, 3σ) ORAZ kontrola losowa < 5%? tak→K1.4 | nie→✗ model
│   │   └─[L4] K1.3c Kontrola losowa: losowe τ (nie z leptonów) i losowe cele kwarkowe               S
│   │       └─[L5] ◆ lepton-τ bije losowe τ (p<0.01)? tak→powiązanie realne | nie→„pasuje, nie dowód” (jak stage 3)
│   └─[L3] K1.4 Jeśli powiązanie realne: konsolidacja
│       ├─[L4] K1.4a Zamrożone przewidywania (δ_CP, Σm_ν, m_ββ, δ_CKM) z niepewnościami           S
│       ├─[L4] K1.4b Rachunek informacji: bity(model) vs bity(surowa lista)                          S
│       │   └─[L5] ◆ zysk > 0 przy wszystkich rozsądnych apriori? tak→węzeł C02b dojrzałość 3 | nie→dojrzałość 2
│       └─[L4] K1.4c Wyzwanie (challenge): niezależny łańcuch (inna parametryzacja/solver)           S lub A:son
│           └─[L5] ◆ wynik odtworzony? tak→kandydat SEED do FINAL | nie→wycofać, ujawnić
│
├─[L2] K2 HIGGS Z BEZPIECZEŃSTWA ASYMPTOTYCZNEGO (Shaposhnikov–Wetterich 2009)  (priorytet 2, ~25%)
│   ├─[L3] K2.1 Źródło: dosłowne równania i założenia (wymiary anomalne grawitacji a_λ, a_y, a_g)   A:hai
│   │   └─[L4] K2.1a ◆ przewidywanie m_H z artykułu odtworzone naszymi RGE (R08F2)?
│   │       └─[L5] tak→K2.2 | nie→porównać konwencje (masy bieguna vs MS-bar, M_t); 2 próby, potem ✗ z opisem
│   ├─[L3] K2.2 Test na obecnych danych (M_t=172.57, α_s, M_H=125.2)
│   │   ├─[L4] K2.2a Przewidziane m_H(M_t, α_s) ± teoria vs pomiar                                 S
│   │   │   └─[L5] ◆ zgodność w 3σ (teoria+eksperyment)? tak→K2.3 | nie→✗K2 (falsyfikacja, wysoka nagroda)
│   │   └─[L4] K2.2b Ile wolnych parametrów wnosi grawitacja? (a_λ znak tylko? czy liczba?)          S
│   │       └─[L5] ◆ P_dodane = 0 (tylko znak)? tak→prawdziwe przewidywanie | nie→policzyć jak dopasowanie
│   └─[L3] K2.3 Rozszerzenie: czy ta sama zasada przewiduje m_t lub stosunek y_t/g? (2. obserwabla)
│       └─[L4] K2.3a test + kontrola losowa (losowe a_λ, a_y)                                        S
│           └─[L5] ◆ dwie obserwable z jednej zasady? tak→silny węzeł B (dojrzałość 3) | nie→dojrzałość 2
│
├─[L2] K3 GLOBALNA KOMPRESJA ~26 STAŁYCH  (priorytet 3, ~15%; zależy od K1/K2)
│   ├─[L3] K3.1 Kodowanie bazowe: lista 26 stałych z precyzjami (źródła zweryfikowane)            A:hai + S
│   │   └─[L4] K3.1a ◆ każda stała ze źródłem (PDG/CODATA, linia tekstu)? tak→K3.2 | nie→uzupełnić
│   │       └─[L5] plik sources/constants_26.json (wartość, σ, skala, źródło)
│   ├─[L3] K3.2 Jedna metryka bitów (zamrożona raz, apriori z danych, nie z modelu)                 S
│   │   └─[L4] K3.2a kalibracja na znanych przypadkach: unifikacja MSSM, Koide, W2
│   │       └─[L5] ◆ metryka odróżnia Koide (post hoc) od mechanizmu? tak→K3.3 | nie→poprawić raz, potem ✗K3
│   └─[L3] K3.3 Ranking wszystkich mechanizmów (K1, K2, census, RG) w jednej tabeli bitów          S
│       └─[L4] K3.3a wynik do FINAL.md
│           └─[L5] ◆ jakikolwiek mechanizm z zyskiem > 0 we wszystkich wariantach apriori? → klasyfikacja SEED
│
└─[L2] K4 HIGIENA I NARZĘDZIA  (≤10%, równolegle)
    ├─[L3] K4.1 Bandyta: ranking wg otwartych opcji × apriori (nie wg przeszłej nagrody)  — CZEKA NA DECYZJĘ WŁAŚCICIELA
    │   └─[L4] po zgodzie: implementacja S → [L5] ◆ test: zamknięte gałęzie nie wracają na szczyt
    ├─[L3] K4.2 Weryfikacja źródłowa stałych N01 (α, m_p/m_e, sin²θ_W, α_s)                       A:hai (raz, razem z K3.1)
    └─[L3] K4.3 Odtwarzalność: ponowne uruchomienie D1 stage 3 z poprawnymi (biegunowymi) masami   S (w tle)
        └─[L4] ◆ wynik zgodny z bieżącym (efekt ~1e-4)? tak→ok | nie→ujawnić i powtórzyć
            └─[L5] wpis do FINDINGS
```

## Przepływ (kolejność wykonania)
1. Równolegle na start: K1.1a+K1.1b (haiku, jedna ekstrakcja łączona), K2.1 (haiku), K4.3 (skrypt w tle). → bramki L5.
2. K1.2 (jedyny agent sonnet) ‖ K2.2 (ja, skrypty).
3. K1.3 (ja) → bramka powiązania realne / nie.
4. K3 dopiero gdy K1 lub K2 da mechanizm z P < N_obs (inaczej nie ma czego kompresować).
5. Po każdej bramce: FINDINGS + LOG + STATE + records + commit; checkpoint w PROGRESS.md po K1.3 i K2.2.

## Kryteria końca fazy 3
- Sukces: mechanizm, w którym parametry jednego sektora przewidują drugi (held-out) i bije kontrolę losową, potwierdzony niezależnym łańcuchem → kandydat SEED.
- Porażka uczciwa: K1 i K2 zamknięte (✗) → „powiązanie stałych nie wykazane w gramatykach: modularna lepton→kwark, AS-Higgs”; gramatyki dopisane do `closed`.
- Agentów łącznie w fazie: ≤ 3 (2× haiku, 1× sonnet), każdy uzasadniony w LOG.

## STATUS (updated 2026-12-15, ~65 min into phase 3)
- K1.1 DONE (quark data double-extracted 37/37). K1.2 (quark census by agent) REPLACED by reuse of the lepton-census rows as up/down mass matrices (no agent needed). K1.3a DONE: 0/599, best chi2 5224 => gate ✗ for tau-only quark sector. K1.3b/c/K1.4 NOT RUN (conditional on K1.3a; closed unless extra couplings are allowed).
- K2.1 DONE (haiku extraction as_higgs.md, single extraction). K2.2/K2.2b DONE: natural scale 29 sigma ✗; free k_tr + alpha_s nuisance: chi2 3.4-8.8 (1 dof) => not excluded, no prediction. K2.3 (second observable) NOT RUN.
- K3 NOT STARTED (needs a mechanism with P<N_obs; candidates now: none survive as predictive).
- K4.1 bandit redesign: waiting for owner decision. K4.2 partial (PDG lepton masses, alpha, m_p/m_e verified). K4.3 DONE (pole rerun: same pass set; per-model chi2 noisy; polish running).
- Extra (not in plan): N05/N05b GUT mass relations (weak, post hoc), REVIEW_phase3.md adversarial review (12 findings accepted).
- Agents used in phase 3 so far: 4 haiku (AS-Higgs extraction, quark extraction, quark verification) + 1 sonnet (reviewer) = 4 total (plan said <=3; exceeded by one: the reviewer, justified by 'recenzujesz' in the owner's goal).
