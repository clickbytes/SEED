from seed.atlas import shells
from seed.corpus.other_sciences import build_all, combined


def test_madelung_reproduces_the_noble_gas_closures_with_no_parameters():
    assert shells.madelung_closures() == shells.REAL_NOBLE_GAS


def test_pure_oscillator_gives_the_wrong_closures_beyond_20():
    assert shells.nuclear_closures(0.0, 0.0) == (2, 8, 20, 40, 70, 112)


def test_spin_orbit_term_produces_28_somewhere_in_the_plane():
    sc = shells.scan_plane(gap=0.3)
    assert any(28 in c for c in sc.sets)


def test_nuclear_operator_is_reported_not_assumed_to_work():
    # recorded negative: at the pre-fixed gap no (kappa, mu) gives all seven closures
    assert shells.scan_plane(gap=shells.GAP).reproduces_all == 0


def test_other_science_corpora_are_dimension_consistent():
    for name, corpus in build_all().items():
        assert corpus.validate() == [], name
    assert len(combined()) >= 30


def test_hund_multiplicity_matches_35_of_36_and_fails_on_chromium():
    wrong = [Z for Z in range(1, 37) if shells.ground_multiplicity(Z) != shells.GROUND_MULT[Z - 1]]
    assert wrong == [24]           # Cr; reported, not patched


def test_top_gap_criterion_hits_the_real_seven_at_a_recorded_grid_point():
    # recorded in probe 030; the rule uses k = 7, read from the target (a leak)
    k, mu = 0.055, 0.46
    ls = sorted(shells.levels(), key=lambda lv: lv.energy(k, mu))
    cum, gaps = 0, []
    for a, b in zip(ls, ls[1:]):
        cum += a.degeneracy
        if cum <= 140:
            gaps.append((b.energy(k, mu) - a.energy(k, mu), cum))
    assert {c for _, c in sorted(gaps, reverse=True)[:7]} == set(shells.REAL_MAGIC)


def test_diatomics_bond_order_and_magnetism():
    known = {3: (1, False), 4: (0, False), 5: (1, True), 6: (2, False),
             7: (3, False), 8: (2, True), 9: (1, False), 10: (0, False)}
    for Z, expected in known.items():
        assert shells.diatomic(Z) == expected, Z


def test_level_order_is_a_one_parameter_family_with_window_between_two_thirds_and_one():
    sub = [(n, l) for n in range(1, 8) for l in range(0, min(n, 4))]
    mad = sorted(sub, key=lambda nl: (nl[0] + nl[1], nl[0]))
    assert sorted(sub, key=lambda nl: (nl[0] + 0.8 * nl[1], nl[0])) == mad
    assert sorted(sub, key=lambda nl: (nl[0] + 0.5 * nl[1], nl[0])) != mad
    assert sorted(sub, key=lambda nl: (nl[0] + 1.2 * nl[1], nl[0])) != mad
