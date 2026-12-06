import sympy as sp

from seed.canonical import node_count, shape_key, subexpressions

G, M, r, c, v = sp.symbols("G M r c v", positive=True)
XI = G * M / (r * c**2)


def test_rational_factor_does_not_make_a_new_shape():
    assert shape_key(XI) == shape_key(2 * XI)
    assert shape_key(XI) == shape_key(XI / 7)


def test_inversion_does_not_make_a_new_shape():
    assert shape_key(XI) == shape_key(1 / XI)


def test_rational_power_does_not_make_a_new_shape():
    assert shape_key(G * M / r) == shape_key(sp.sqrt(G * M / r))
    assert shape_key(G * M / r) == shape_key(sp.sqrt(2 * G * M / r))


def test_different_structures_stay_different():
    assert shape_key(XI) != shape_key(G * M / r**2)
    assert shape_key(v / c) != shape_key(XI)


def test_subexpressions_skip_atoms_and_numbers():
    found = {sp.sstr(e) for e in subexpressions(XI + 1)}
    assert all(s not in found for s in ("G", "M", "1", "2"))
    assert any("G*M" in s for s in found)


def test_node_count_grows_with_structure():
    assert node_count(G) == 1
    assert node_count(G * M) > node_count(G)
    assert node_count(XI) > node_count(G * M)
