import math

from seed import meter


def test_enumeration_is_deterministic_and_nonempty():
    a = meter.enumerate_levels([137.036], max_leaves=3)
    b = meter.enumerate_levels([137.036], max_leaves=3)
    assert a[1] and a[2] and a[3]
    assert [v for v, _ in a[3]] == [v for v, _ in b[3]]


def test_planted_formula_is_flagged_and_random_target_is_not():
    levels = meter.enumerate_levels([137.0], max_leaves=4)
    planted = 5**math.pi - math.e**3          # four leaves, inside the grammar
    hit = meter.calibrate(planted, 1e-12, levels, n_null=600)
    assert hit.best_p < 0.01
    miss = meter.calibrate(137.036, 1e-10, levels, n_null=600)
    assert miss.corrected_p > 0.1, "an arbitrary constant must not look significant"


def test_budget_bits_follow_precision():
    cal = meter.calibrate(137.036, 2 ** -20, meter.enumerate_levels([137.036], 2), n_null=50)
    assert abs(cal.budget_bits - 20) < 1e-9


def test_formula_cost_is_charged():
    levels = meter.enumerate_levels([1836.15], max_leaves=3)
    cal = meter.calibrate(6 * math.pi**5, 1e-10, levels, n_null=300)
    row = [s for s in cal.sizes if s.leaves == 3][0]
    assert row.bits_paid == 5 * meter.BITS_PER_TOKEN


def test_near_integer_target_loses_its_false_significance_with_a_matched_null():
    from seed import meter
    target = 1.999008                               # deuteron/proton mass ratio, near 2 for nuclear reasons
    levels = meter.enumerate_levels([target], 4)
    plain = meter.calibrate(target, 4e-12, levels, n_null=400)
    matched = meter.calibrate(target, 4e-12, levels, n_null=400, match_integer=True)
    assert plain.corrected_p < 0.05 < matched.corrected_p


def test_integer_matching_does_not_trigger_for_large_non_integer_targets():
    # regression (iteration 11): the first criterion was a relative 5%, which every target above ~20 satisfied
    from seed import meter
    target = 40.87292
    levels = meter.enumerate_levels([target], 3)
    plain = meter.calibrate(target, 1e-8, levels, n_null=200)
    matched = meter.calibrate(target, 1e-8, levels, n_null=200, match_integer=True)
    assert plain.corrected_p == matched.corrected_p


def test_fraction_matched_null_removes_the_near_39_over_5_artefact():
    from seed import meter
    target = 7.799996                              # (mu_p/mu_N)^2, near 39/5 by coincidence
    levels = meter.enumerate_levels([target], 4)
    plain = meter.calibrate(target, 5.9e-10, levels, n_null=400)
    matched = meter.calibrate(target, 5.9e-10, levels, n_null=400, match_rational=True)
    assert plain.corrected_p < 0.05 < matched.corrected_p
