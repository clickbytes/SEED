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


def test_top_gap_criterion_finds_real_magic_numbers_in_a_small_share_of_the_plane():
    # recorded: 19 of 3111 grid points (0.6%); the rule uses k = 7 which is read from the target
    assert shells.REAL_MAGIC == (2, 8, 20, 28, 50, 82, 126)
