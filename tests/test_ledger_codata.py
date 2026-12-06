from pathlib import Path

import pytest

from seed import codata
from seed.ledger import Link, Status, build

DATA = codata.DEFAULT_PATH
needs_data = pytest.mark.skipif(not Path(DATA).exists(), reason="data/codata-2022 not present")


@needs_data
def test_codata_parses_the_whole_listing():
    rows = codata.parse(DATA)
    assert len(rows) == 355
    assert rows["Planck constant"].exact and rows["Planck constant"].uncertainty == 0.0
    assert not rows["fine-structure constant"].exact
    assert 1e-10 < rows["fine-structure constant"].relative_uncertainty < 1e-9


@needs_data
def test_registry_values_match_codata():
    from seed.symbols import REGISTRY
    rows = codata.parse(DATA)
    for sym, row in (("alpha", "fine-structure constant"), ("G", "Newtonian constant of gravitation"),
                     ("m_e", "electron mass"), ("m_p", "proton mass")):
        assert REGISTRY[sym].value == rows[row].value, sym


def test_ledger_is_consistent():
    assert build().check() == []


def test_standard_model_has_twenty_six_inputs():
    assert len(build().roots(tag="sm")) == 26


def test_hypotheses_are_off_the_verified_graph():
    ledger = build()
    assert len(ledger.roots(include_proposed=True, tag="sm")) == 23
    for n in ledger:
        if n.proposed_parents:
            assert not n.parents, f"{n.name} must not claim a verified derivation"


def test_relabelling_explains_nothing():
    ledger = build()
    assert all(n.link is Link.RELABELLING for n in ledger if n.name.startswith("y_"))
    assert not any(n.name.startswith("y_") for n in ledger.explained())


def test_every_derived_node_traces_back_to_roots_or_conventions():
    ledger = build()
    for n in ledger.with_status(Status.DERIVED):
        ancestors = ledger.ancestors(n.name)
        assert ancestors, n.name
        assert all(ledger[a].status is not Status.DERIVED or ledger[a].parents for a in ancestors)


@needs_data
def test_fill_from_codata_sets_sourced_values():
    filled = build().fill_from_codata(codata.parse(DATA))
    assert filled["alpha"].sourced and filled["alpha"].value > 0
    assert filled["m_p"].value is not None
