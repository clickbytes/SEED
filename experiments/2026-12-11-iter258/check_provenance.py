"""Audit NuFIT's projection layout and compare fixed SEED benchmark values."""
from itertools import combinations, product
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def intersection(a, b):
    result = max(a[0], b[0]), min(a[1], b[1])
    return result if result[0] <= result[1] else None


def circular_distance(low, high):
    """Gap of two unrolled circular intervals in degrees."""
    shifts = (-720, -360, 0, 360, 720)
    return min(max(0., low[0]-(high[1]+shift), high[0]+shift-low[1]) for shift in shifts)


def parity_control(layout, variables):
    states = list(product((0, 1), repeat=len(variables)))
    indexes = [tuple(variables.index(axis) for axis in section) for section in layout]
    query = tuple(0 for _ in variables)
    def objective(state):
        return 12 if (state[variables.index("T12")]+state[variables.index("T13")]
                      +state[variables.index("DCP")]) % 2 == 0 else 0
    lower_at_query = [
        min(objective(state) for state in states if all(state[i] == query[i] for i in indices))
        for indices in indexes
    ]
    assert max(lower_at_query) == 0 and objective(query) == 12
    return {"full_cost_at_query": objective(query), "max_released_projection_at_query": max(lower_at_query)}


def main():
    source = read(HERE / "nufit61_provenance.json")
    layout = [tag.split("/") for tag in source["section_tags"]]
    angles_and_phase = {"T12", "T13", "T23", "DCP"}
    variables = list(source["axes"])
    sizes = {str(n): sum(len(section) == n for section in layout) for n in range(1, 4)}
    assert sizes == {"1": 6, "2": 15, "3": 1}
    assert all(any(set(pair) == set(section) for section in layout) for pair in combinations(variables, 2))
    has_joint = any(angles_and_phase <= set(section) for section in layout)
    assert not has_joint
    midpoint = read(ROOT / "2026-12-11-iter221" / "output-midpoint.txt")
    scale = read(ROOT / "2026-12-11-iter257" / "output-scale.txt")
    center, error = midpoint["target"][0], midpoint["tolerance"][0]
    target_phase = center-error, center+error
    central = {"T12": midpoint["derived_solar"], "T13": midpoint["target"][3],
               "T23": midpoint["target"][2], "DMA": 2.514}
    assert circular_distance((20, 25), (114, 405)) == 0
    assert circular_distance((0, 4), (125, 365)) == 0
    comparisons = []
    for label, release in source["normal_ordering_table"].items():
        published = release["intervals_3sigma"]
        center = release["DMA_best_fit"]
        minus, plus = release["DMA_errors_1sigma_minus_plus"]
        one_sigma = (center-minus)/1000, (center+plus)/1000
        three_sigma = tuple(v/1000 for v in published["DMA"])
        scale_overlaps = [{"branch": branch["branch"],
                           "window_intersection_1sigma_eV2":
                             intersection(branch["scale_for_mass_window_eV2"], one_sigma),
                           "window_intersection_3sigma_eV2":
                             intersection(branch["scale_for_mass_window_eV2"], three_sigma)}
                          for branch in scale["scale_enclosures"]]
        comparisons.append({"dataset": label, "delta_gap_degrees_from_target_band_to_marginal_3sigma":
                            circular_distance(target_phase, published["DCP"]),
                            "other_central_inputs_within_scalar_3sigma":
                               {axis: published[axis][0] <= value <= published[axis][1] for axis, value in central.items()},
                            "fixed_mass_normalization_in_scalar_1sigma": one_sigma[0] <= 0.002514 <= one_sigma[1],
                            "conditional_257_overlaps": scale_overlaps})
    result = {"release": source["release"], "projection_counts": sizes,
              "public_joint_four_angle_phase": has_joint, "target_delta_band_degrees": target_phase,
              "retrospective_scalar_checks": comparisons,
              "synthetic_projection_ambiguity": parity_control(layout, variables)}
    destination = HERE / "output-provenance.json"
    destination.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
