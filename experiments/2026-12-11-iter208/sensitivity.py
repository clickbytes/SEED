"""Translate the sampled Majorana ranges into measurement requirements."""

import json
import math
from pathlib import Path


ROOT = Path(__file__).parent.parent
PROFILE = ROOT / "2026-12-11-iter207" / "output-profile.txt"


def main():
    rows = json.loads(PROFILE.read_text(encoding="utf-8"))
    envelopes = {}
    for alignment in ("120", "102"):
        cases = [case for row in rows if row["alignment"] == alignment
                 for case in row["cases"] if case["cap_degrees"] == 2]
        envelopes[alignment] = [min(case["min"]["mee_meV"] for case in cases),
                                max(case["max"]["mee_meV"] for case in cases)]
    lower_end, upper_start = envelopes["120"][1], envelopes["102"][0]
    gap = upper_start-lower_end
    result = {"envelopes_meV": envelopes, "gap_meV": gap}
    if gap>0:
        error = gap/2
        fractional = gap/(upper_start+lower_end)
        sigma_95, sigma_3 = error/1.959963984540054, error/3
        assert math.isclose(lower_end+error, upper_start-error)
        assert math.isclose(lower_end*(1+fractional), upper_start*(1-fractional))
        events = (upper_start/(2*sigma_3))**2
        design_years = 1.3e28
        half_life = [[design_years*(design/mass)**2 for design in (9.4,21.4)]
                     for mass in (lower_end, upper_start)]
        for i in range(2):
            assert math.isclose(half_life[0][i]/half_life[1][i],(upper_start/lower_end)**2)
        result.update(
            max_additive_allowance_meV=error,
            sigma_at_95pct_meV=sigma_95,
            sigma_at_3sigma_meV=sigma_3,
            max_fractional_amplitude_allowance=fractional,
            ideal_signal_events=events,
            ge_half_life_years_at_boundaries=half_life,
            nEXO_design_half_life_years=1.35e28,
        )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
