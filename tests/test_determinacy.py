import sympy as sp

from seed.corpus import load
from seed.determinacy import DeterminacyClass as D
from seed.determinacy import analyse, is_monomial, report


def _eq(eid):
    return load()[eid]


def test_circular_orbit_speed_is_fixed_by_units():
    d = analyse(_eq("grav.circular_orbit_speed"))
    assert d.cls is D.FIXED and d.groups == 1 and d.number == 1


def test_escape_speed_number_is_sqrt_two():
    assert analyse(_eq("grav.escape_speed")).number == sp.sqrt(2)


def test_lorentz_factor_is_a_function():
    assert analyse(_eq("rel.lorentz_factor")).cls is D.FUNCTION


def test_coulomb_force_is_a_power_law_with_a_free_group():
    d = analyse(_eq("em.coulomb_force"))
    assert d.cls is D.POWER and d.groups == 2


def test_monomial_detection():
    x, y = sp.symbols("x y", positive=True)
    assert is_monomial(3 * x**2 / y)
    assert not is_monomial(x + y)
    assert not is_monomial(sp.sqrt(1 - x))


def test_report_partitions_the_corpus():
    rep = report(load())
    assert sum(len(rep.of(c)) for c in D) == len(rep.entries)
    # no measured number appears: only geometry, counting, convention
    assert all("alpha" not in n for n in rep.distinct_numbers())
