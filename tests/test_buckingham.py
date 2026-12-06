from seed.buckingham import expected_group_count, pi_groups
from seed.canonical import shape_key
from seed.symbols import REGISTRY


def test_compactness_is_the_only_group_of_G_M_r_c():
    names = ["G", "M", "r", "c"]
    assert expected_group_count(names) == 1
    groups = pi_groups(names)
    assert len(groups) == 1
    xi = REGISTRY["G"].sym * REGISTRY["M"].sym / (REGISTRY["r"].sym * REGISTRY["c"].sym ** 2)
    # the basis is not unique, but it must be the same shape up to inversion
    assert shape_key(groups[0].expr) == shape_key(xi)


def test_groups_are_dimensionless():
    from seed.dimcheck import dimension_of

    for group in pi_groups(["hbar", "G", "c", "m_e"]):
        assert dimension_of(group.expr, REGISTRY).is_dimensionless


def test_count_matches_buckingham_prediction():
    names = ["hbar", "G", "c", "m_e", "m_p"]
    assert len(pi_groups(names)) == expected_group_count(names)
