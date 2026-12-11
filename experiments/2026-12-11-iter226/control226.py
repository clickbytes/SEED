"""Deterministic numerical and forecast-independence controls for iter226."""
import json
import math
from pathlib import Path

HERE = Path(__file__).parent
REPO = HERE.parents[1]
DOC = REPO / "docs"


def read(rel):
    return (DOC / rel).read_text(encoding="utf-8")


def require(text, needle, label):
    if needle not in text:
        raise AssertionError(f"missing recorded source control {label}: {needle!r}")


def e16_x(s, t):
    return t * (1 - s * s) / (s * s * (1 + math.sqrt(1 - t)) ** 2)


def e17_t(s12sq, s23sq, s13sq, delta_deg):
    s12, s23, s13 = math.sqrt(s12sq), math.sqrt(s23sq), math.sqrt(s13sq)
    c12, c23 = math.sqrt(1 - s12sq), math.sqrt(1 - s23sq)
    return (s12sq * s23sq + c12**2 * c23**2 * s13sq
            - 2 * s12 * c12 * s23 * c23 * s13 * math.cos(math.radians(delta_deg)))


def main():
    foundation = read("foundation.md")
    register = read("predictions.md")
    sealed = read("sealed-rows-map.md")
    i140 = read("iterations/iter-140-report.md")
    i146 = read("iterations/iter-146-report.md")
    i147 = read("iterations/iter-147-report.md")
    i164 = read("iterations/iter-164-report.md")
    i171 = read("iterations/iter-171.md")
    i171r = read("iterations/iter-171-report.md")
    i186 = read("iterations/iter-186.md")
    i186r = read("iterations/iter-186-report.md")
    i192 = read("iterations/iter-192.md")
    i192r = read("iterations/iter-192-report.md")

    # Provenance assertions: the input numbers below are copied from these records.
    require(foundation, "1.22 × 10¹⁹ GeV", "Planck endpoint")
    require(foundation, "factor of about 1.9", "endpoint beta-scale sensitivity")
    require(foundation, "170.97 ± 0.48 GeV", "E1 sealed prediction")
    require(sealed, "170.776 GeV", "tangency comparator")
    require(foundation, "+1.3 × 10⁻⁴", "SM beta residual")
    require(foundation, "+7.0 × 10⁻⁵", "resident beta residual")
    require(i146, "0.070, 0.087 → x_m = 0.11 GeV", "E1 matching budget")
    require(i146, "0.357, 0.053, 0.001 → x_in = 0.36 GeV", "E1 input budget")
    require(i164, "0.067", "E14 lambda component")
    require(i164, "0.260", "E14 alpha_s component")
    require(i164, "The α_s correlation between the prediction and a future measurement is not modelled.",
            "recorded covariance limitation")
    require(register, "not independent of E1", "E2 dependency")
    require(sealed, "E1, E2, E14, one test", "single F1 test cluster")
    require(i171, "new exposure collected after registration", "E16 exposure rule")
    require(i171, "free of external reactor constraints", "E16 reactor rule")
    require(i186, "using beam exposure collected after this local registration", "E17 exposure rule")
    require(i186, "both orderings and octants permitted", "E17 order/octant rule")
    require(i192, "new charmless B-decay exposure", "E18 exposure rule")
    require(i192, "without using CKM global-fit angles", "E18 input rule")
    require(i192r, "They use overlapping data", "E18 overlap caution")

    # F1: recorded quadrature, same-branch scale/tangency contrasts, and present T values.
    e1_components = {"matching_GeV": .11, "inputs_GeV": .36, "nonperturbative_GeV": .30}
    e1_sigma = math.sqrt(sum(v * v for v in e1_components.values()))
    e1_mass, e1_total_sigma = 170.97, .48
    mc_delta = 172.57 - e1_mass
    mc_total = math.sqrt(e1_total_sigma**2 + .50**2 + .29**2)
    mc_t = mc_delta / mc_total
    xs_delta = 172.4 - e1_mass
    xs_total = math.sqrt(e1_total_sigma**2 + .70**2)
    xs_t = xs_delta / xs_total
    tangent = 170.776
    e1_critical_exact = 170.972
    tangent_delta = e1_critical_exact - tangent
    old_mpl, old_reduced = 170.81, 170.79

    # E14: independent quadrature of the six components in the report.
    e14_components = {"lambda": .067, "yt": .083, "alpha_s": .260,
                      "mh": .051, "mw": .001, "four_loop_truncation": .011}
    e14_sigma = math.sqrt(sum(v * v for v in e14_components.values()))

    # E2's raw alpha_s-only residual is not a second full-budget statistic.
    alpha_s_raw_1724 = abs(.1216 - .1180) / .0009
    alpha_s_raw_17257 = abs(.1220 - .1180) / .0009
    naive_independent_z = math.sqrt(xs_t**2 + alpha_s_raw_1724**2)

    # This ratio is explicitly diagnostic only: the two beta values are at
    # different model/input points, not at two Planck endpoints.
    beta_sm_f1 = 1.3e-4
    beta_resident_f1 = 7.0e-5
    unrelated_beta_ratio = beta_sm_f1 / beta_resident_f1

    # E16 central equation and exact three-marginal-error rectangle.
    s, ds = .2251, .0008
    t, dt = .0833, .0022
    e16_centre = e16_x(s, t)
    step_s, step_t = 1e-7, 1e-7
    dxd_s = (e16_x(s + step_s, t) - e16_x(s - step_s, t)) / (2 * step_s)
    dxd_t = (e16_x(s, t + step_t) - e16_x(s, t - step_t)) / (2 * step_t)
    e16_sigma = math.hypot(dxd_s * ds, dxd_t * dt)
    e16_3sigma = [e16_x(s + 3 * ds, t - 3 * dt),
                  e16_x(s - 3 * ds, t + 3 * dt)]

    # E17: reproduce the recorded central phase solutions from the central angles.
    s12sq, s23sq, s13sq = .3088, .470, .02248
    s12, s23, s13 = map(math.sqrt, (s12sq, s23sq, s13sq))
    c12, c23 = math.sqrt(1 - s12sq), math.sqrt(1 - s23sq)
    a = s12sq * s23sq + c12**2 * c23**2 * s13sq
    b = 2 * s12 * c12 * s23 * c23 * s13
    cos_delta = (a - 1 / 6) / b
    phase_low = math.degrees(math.acos(cos_delta))
    phase_high = 360 - phase_low
    invariant_low = e17_t(s12sq, s23sq, s13sq, phase_low)
    invariant_high = e17_t(s12sq, s23sq, s13sq, phase_high)

    # Check that arithmetic reproduces the recorded rounded values.
    assert abs(e1_sigma - .48) < .01
    assert abs(mc_t - 2.12) < .03 and abs(xs_t - 1.68) < .03
    assert abs(e14_sigma - .29) < .01
    assert abs(tangent_delta - .196) < .002
    assert abs((old_mpl - old_reduced) - .02) < 1e-12
    assert abs(e16_centre - .40731677) < 2e-6
    assert abs(e16_sigma - .01164214) < 3e-5
    assert abs(e16_3sigma[0] - .3654671094) < 2e-7
    assert abs(e16_3sigma[1] - .4512138756) < 2e-7
    assert abs(phase_low - 101.09) < .02 and abs(phase_high - 258.91) < .02
    assert abs(invariant_low - 1 / 6) < 1e-12 and abs(invariant_high - 1 / 6) < 1e-12

    output = {
        "iteration": 226,
        "f1": {
            "sealed_Mpl_critical_top_GeV": e1_mass,
            "iter164_exact_Mcrit_GeV": e1_critical_exact,
            "recorded_prediction_sigma_GeV": e1_total_sigma,
            "quadrature_from_reported_components_GeV": e1_sigma,
            "recorded_components": e1_components,
            "tangency_critical_top_GeV_exploratory": tangent,
            "Mpl_minus_tangency_GeV": tangent_delta,
            "difference_in_E1_sigma": tangent_delta / e1_total_sigma,
            "older_same_run_endpoint_pair_GeV": {"Mpl": old_mpl, "reduced": old_reduced,
                                                  "difference": old_mpl - old_reduced},
            "reported_spread_over_three_endpoint_scales_GeV": .03,
            "raw_critical_masses_at_all_three_scales_in_local_record": False,
            "reported_spread_over_three_endpoint_scales_GeV": .03,
            "raw_critical_masses_at_all_three_scales_in_local_record": False,
            "MC_T_recomputed_rounded": mc_t,
            "cross_section_T_recomputed_rounded": xs_t,
            "E2_alpha_s_only_sigma": {"Mt_172.4": alpha_s_raw_1724,
                                      "Mt_172.57": alpha_s_raw_17257},
            "invalid_naive_combined_sigma_if_treated_independent": naive_independent_z,
        },
        "e14": {"components_GeV": e14_components, "quadrature_GeV": e14_sigma,
                "recorded_GeV": .29,
                "dependency": "same F1 critical top, alternate mass scheme; do not score with E1"},
        "f2": {
            "definition": "beta_lambda at selected endpoint equals zero",
            "recorded_SM_beta_at_F1": beta_sm_f1,
            "recorded_resident_beta_at_F1": beta_resident_f1,
            "different_case_value_ratio_diagnostic_only": unrelated_beta_ratio,
            "endpoint_scale_factor_claim": 1.9,
            "endpoint_beta_raw_values_present_in_local_record": False,
            "endpoint_scale_factor_independently_reproduced": False,
            "tangency_is_not_F2_at_Mpl": True,
            "reported_touching_scale_GeV": 4.8e17,
            "recorded_strong_F1_and_F2_point": {"Mt_GeV": 174.25, "Mh_GeV": 131.97,
                                                 "Mh_gap_GeV": 131.97 - 125.20,
                                                 "recorded_significance": 4.4},
        },
        "e16": {"central_sin2_theta23": e16_centre, "propagated_sigma": e16_sigma,
                "three_marginal_error_rectangle": e16_3sigma,
                "qualifier": "post-registration new DUNE/Hyper-K beam-only likelihood or sets; both octants/orders; no external reactor; use frozen 99.7%/68% rule"},
        "e17": {"central_angle_inputs_sin2": [s12sq, s23sq, s13sq],
                "central_phase_solutions_deg": [phase_low, phase_high],
                "T_reconstructed_at_both_solutions": [invariant_low, invariant_high],
                "qualifier": "new DUNE/Hyper-K beam exposure; joint coverage of four mixings and both octants/orders or calibrated profile in (T,ordering); project 99.7% to normal ordering"},
        "e18": {"frozen_alpha_band_deg": [88.4, 89.3],
                "qualifier": "new Belle-II/LHCb direct isospin exposure; calibrated alpha profile/confidence sets; keep ambiguities; no CKM global-fit angles"},
        "dependency_audit": {
            "E1_E2_E14": "one F1/top test; E2 is inverse reading, E14 alternate scheme",
            "E5": "current outcome depends on E1; not a separate top test",
            "E16_E17": "possible shared DUNE/Hyper-K exposure and PMNS observables; require a joint likelihood or disjoint exposure",
            "E18_current_comparisons": "PDG and Belle II current samples overlap; neither is prospective confirmation",
            "alpha_s_future_covariance": "not recorded/modelled in iter164; cannot combine forecast and future alpha_s as independent",
            "no_qualifying_exposure": "PENDING; zero evidence bits; do not infer a null result",
        },
        "source_controls": {
            "E16_protocol": "docs/iterations/iter-171.md",
            "E17_protocol": "docs/iterations/iter-186.md",
            "E18_protocol": "docs/iterations/iter-192.md",
            "F1_F2_definitions": "docs/foundation.md and docs/sealed-rows-map.md",
            "prospective_measurements_only": True,
            "evidence_bits_booked": False,
        },
    }
    destination = HERE / "output-control.json"
    destination.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
