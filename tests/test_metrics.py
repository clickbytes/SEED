import sympy as sp

from seed.corpus import load
from seed.metrics import DEFAULT_COST, corpus_cost, rewrite
from seed.symbols import REGISTRY

G, M, r, c, v = (REGISTRY[n].sym for n in ("G", "M", "r", "c", "v"))


def test_corpus_cost_is_positive():
    assert corpus_cost(load()) > 0


def test_definition_cost_is_charged_to_the_result():
    result = rewrite(load(), G * M / (r * c**2), "Xi_g")
    assert result.definition_cost > 0
    assert result.cost_after == result.cost_after_equations + result.definition_cost
    # the honest number must be the smaller one
    assert result.reduction < result.naive_reduction


def test_known_parameter_shortens_the_equations_it_belongs_to():
    result = rewrite(load(), G * M / (r * c**2), "Xi_g")
    assert "grav.time_dilation_static" in result.shortened
    assert "grav.redshift_static" in result.shortened


def test_beta_covers_the_relativistic_family():
    result = rewrite(load(), v / c, "beta")
    assert "rel.lorentz_factor" in result.shortened
    assert 0 < result.coverage < 100


def test_a_structure_nothing_uses_buys_nothing():
    junk = REGISTRY["k_B"].sym * REGISTRY["T"].sym / REGISTRY["sigma_cross"].sym
    result = rewrite(load(), junk, "Junk")
    assert result.shortened == []
    assert result.reduction < 0  # you paid for a definition and gained nothing
