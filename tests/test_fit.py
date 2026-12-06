import numpy as np

from seed import fit

GRID = [1, 2, 3, 4, 5, 6]


def _eval(expr: str, n):
    return eval(expr.replace("^", "**"), {"n": np.asarray(n, dtype=float)})


def test_expression_strings_match_their_vectors():
    sp = fit.build(GRID, leaves=("n", 1, 2, 3), max_leaves=4)
    rng = np.random.default_rng(0)
    for row in rng.choice(sp.size, size=60, replace=False):
        assert np.allclose(_eval(sp.expr(int(row)), GRID), sp.values[row], rtol=1e-9), sp.expr(int(row))


def test_planted_law_is_recovered():
    sp = fit.build(GRID, leaves=("n", 1, 2, 3), max_leaves=4)
    y = 7.3 / np.array(GRID, dtype=float) ** 2 * (1 + 1e-5 * np.array([1, -1, 1, -1, 1, -1]))
    res = fit.search(sp, y, n_null=100)
    assert res.p_chance < 0.05
    assert np.allclose(_eval(res.expr, GRID) / _eval(res.expr, GRID)[0], y / y[0], rtol=1e-3)


def test_junk_is_not_flagged():
    sp = fit.build(GRID, leaves=("n", 1, 2, 3), max_leaves=4)
    rng = np.random.default_rng(1)
    y = np.exp(rng.uniform(0, 3, size=6))
    assert fit.search(sp, y, n_null=100).p_chance > 0.05


def test_kepler_third_law_is_recovered_from_planetary_data():
    import numpy as np
    from seed import fit
    a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19])
    T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01])
    sp = fit.build(a, leaves=("n", 1, 2, 3, 4), max_leaves=4)
    res = fit.search(sp, T, "scale", n_null=50, null="matched")
    assert fit.same_shape(sp, res.row, a ** 1.5)


def test_mdl_mode_prefers_the_shorter_of_two_equally_good_shapes():
    import numpy as np
    from seed import fit
    n = np.array([1, 2, 3, 4, 5, 6.0])
    sp = fit.build(n, leaves=("n", 1, 2, 3, 4), max_leaves=4)
    res = fit.search(sp, 3.7 * n**2 * (1 + 1e-3 * np.array([1, -1, 1, -1, 1, -1])), "mdl", n_null=20, null="matched")
    assert fit.same_shape(sp, res.row, n**2)
