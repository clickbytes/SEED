from seed import feynman


def test_all_equations_are_homogeneous_under_the_assignments():
    eqs = feynman.load()
    assert len(eqs) == 100
    bad = [(e["id"], feynman.check(e)[1]) for e in eqs if not feynman.check(e)[0]]
    assert bad == []


def test_checker_rejects_a_wrong_assignment():
    eq = next(e for e in feynman.load() if e["id"] == "I.14.3")      # U = m g z
    saved = dict(feynman.ASSIGN["I.14.3"])
    try:
        feynman.ASSIGN["I.14.3"]["g"] = "vel"
        assert not feynman.check(eq)[0]
    finally:
        feynman.ASSIGN["I.14.3"].clear(); feynman.ASSIGN["I.14.3"].update(saved)
