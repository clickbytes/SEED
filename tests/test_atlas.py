import pytest

from seed.atlas import AdditiveComposition, Feature, SignatureSpec
from seed.atlas.composition import evaluate
from seed.atlas.control_set import CONTROL_OBJECTS, DISCRIMINATION_PAIRS
from seed.atlas.signature import LeakageError, Role
from seed.dimensions import Dimension, named


def _spec(leaky: bool) -> SignatureSpec:
    inputs = [Feature("charge_e", named("dimensionless"), Role.INPUT, "total charge")]
    if leaky:
        inputs.append(Feature("mu", named("magnetic_moment"), Role.INPUT, "moment"))
    target = Feature("mu", named("magnetic_moment"), Role.TARGET, "moment",
                     determined_by=("mu",))
    return SignatureSpec("test", tuple(inputs) + (target,))


def test_leakage_is_refused():
    with pytest.raises(LeakageError):
        _spec(leaky=True).check_leakage()
    _spec(leaky=False).check_leakage()


def test_discrimination_pairs_share_composition():
    for a_key, b_key, _ in DISCRIMINATION_PAIRS:
        a, b = CONTROL_OBJECTS[a_key], CONTROL_OBJECTS[b_key]
        assert a.composition == b.composition
        assert a.targets != b.targets


def test_additive_baseline_fails_every_discrimination():
    report = evaluate(AdditiveComposition())
    assert report.failed_discriminations
    assert not report.passed_discriminations


def test_additive_baseline_misses_binding_energy():
    report = evaluate(AdditiveComposition())
    errors = report.relative_errors()
    assert errors[("h2_molecule", "binding_energy_J")] > 0.5


def test_control_values_are_marked_unsourced():
    assert all(not obj.sourced for obj in CONTROL_OBJECTS.values())
