import pytest
import sympy as sp

from seed.dimcheck import DimensionError, dimension_of, is_consistent
from seed.dimensions import DIMENSIONLESS, Dimension, named
from seed.symbols import REGISTRY


def test_algebra_is_exact():
    energy = named("mass") * named("velocity") ** 2
    assert energy == named("energy")
    assert (named("energy") / named("energy")).is_dimensionless


def test_fractional_exponents():
    planck_length = (named("action") * named("gravitational_constant") / named("velocity") ** 3) ** sp.Rational(1, 2)
    assert planck_length == named("length")


def test_registry_symbols_are_dimensionally_typed():
    assert REGISTRY["c"].dimension == named("velocity")
    assert REGISTRY["alpha"].is_dimensionless


def test_sum_of_mismatched_dimensions_is_rejected():
    c, m = REGISTRY["c"].sym, REGISTRY["m"].sym
    with pytest.raises(DimensionError):
        dimension_of(c + m, REGISTRY)


def test_transcendental_requires_dimensionless_argument():
    r = REGISTRY["r"].sym
    with pytest.raises(DimensionError):
        dimension_of(sp.log(r), REGISTRY)
    assert dimension_of(sp.log(r / r), REGISTRY) == DIMENSIONLESS


def test_is_consistent_reports_the_mismatch():
    ok, why = is_consistent(REGISTRY["E"].sym, REGISTRY["m"].sym, REGISTRY)
    assert not ok and "!=" in why
