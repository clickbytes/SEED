from seed.corpus import load
from seed.equations import Kind
from seed.mining import group_by_shape


def test_corpus_loads_strictly():
    corpus = load(strict=True)
    assert len(corpus) >= 150


def test_every_entry_is_scoped_and_sourced():
    for eq in load():
        assert eq.regime, f"{eq.eid} has no regime"
        assert eq.source, f"{eq.eid} has no source"


def test_definitions_are_labelled_as_such():
    corpus = load()
    definitions = {eq.eid for eq in corpus.of_kind(Kind.DEFINITION, Kind.IDENTITY)}
    # methodology rule 3: these must never be counted as discovered laws
    assert "em.fine_structure_definition" in definitions
    assert "rel.beta_definition" in definitions


def test_rewrites_declare_what_they_rewrite():
    for eq in load():
        for tag in eq.tags:
            if tag.startswith("rewrite-of:"):
                assert load()[tag.split(":", 1)[1]]


def test_no_unflagged_algebraic_duplicates():
    duplicates = group_by_shape(load())
    assert duplicates == {}, f"unflagged duplicate statements: {duplicates}"
