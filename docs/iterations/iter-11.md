# Iteration 11 plan (2026-12-06): 4-leaf recall, and Koide with sigmas

Branch `iter-11`. Rules written before the runs. Smoke check: `meter._combine` on two known values returns expected sums and products; the Koide quantity computed on the real electron, muon and tau masses is near 2/3 (checked by hand: ~0.6666).

| Node | Rule | Gate |
|---|---|---|
| 11X1 | plant 20 four-leaf formula values (random product of a 2-leaf and a 2-leaf value from the enumerated levels, window 1.2..5000), measurement error u in {1e-4, 1e-6, 1e-8, 1e-10}, `calibrate(match_integer=True)`, 1,000 nulls; detection = corrected p < 0.05; 40 random targets for false alarms | report; the iter-10 negative is called "informative" only at u where 4-leaf detection >= 80% |
| 11X5 Koide | masses from CODATA (m_mu/m_e, m_tau/m_e with uncertainties; m_e as unit); Q = (m_e + m_mu + m_tau) / (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau))^2; deviation of Q from 2/3 in sigma by propagating the three uncertainties (independent); the predicted m_tau from Q = 2/3 with the measured m_e, m_mu, and its deviation from measured m_tau in sigma | report: pass if |Q - 2/3| <= 3 sigma. The meter's p-value is not used (the target 2/3 is the registered hypothesis, not found by search) |
