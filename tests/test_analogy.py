from seed.analogy import analyse, skeleton
from seed.corpus import load
from seed.equations import Corpus


def test_newton_and_coulomb_share_a_form_across_domains():
    rep = analyse(load())
    joint = [c for c in rep.power
             if {"grav.newton_force", "em.coulomb_force"} <= set(c.equation_ids)]
    assert joint and joint[0].cross_domain


def test_gravitational_and_special_relativistic_factor_share_a_skeleton():
    rep = analyse(load())
    joint = [c for c in rep.skeleton_classes
             if {"grav.time_dilation_static", "rel.lorentz_factor"} <= set(c.equation_ids)]
    assert joint and joint[0].cross_domain


def test_empty_corpus_gives_empty_report():
    rep = analyse(Corpus())
    assert rep.power == [] and rep.cross_domain() == []


def test_skeleton_forgets_symbols():
    from seed.symbols import REGISTRY
    G, M, r = (REGISTRY[n].sym for n in ("G", "M", "r"))
    q, q2 = REGISTRY["q1"].sym, REGISTRY["q2"].sym
    assert skeleton(G * M / r) == skeleton(q * q2 / r)
