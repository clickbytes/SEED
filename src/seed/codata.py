"""Reader for the NIST CODATA ``allascii.txt`` listing (kept under ``data/``)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parents[2] / "data" / "codata-2022" / "allascii.txt"


@dataclass(frozen=True, slots=True)
class Row:
    name: str
    value: float
    #: standard uncertainty in the unit of ``value``; 0.0 when exact
    uncertainty: float
    exact: bool
    unit: str

    @property
    def relative_uncertainty(self) -> float:
        return self.uncertainty / abs(self.value) if self.value else float("inf")

    @property
    def dimensionless(self) -> bool:
        return self.unit == ""


def parse(path: str | Path = DEFAULT_PATH) -> dict[str, Row]:
    """All rows of the listing, keyed by quantity name."""
    rows: dict[str, Row] = {}
    started = False
    with open(path, encoding="ascii", errors="replace") as handle:
        for line in handle:
            if line.startswith("-----"):
                started = True
                continue
            if not started or not line.strip():
                continue
            parts = re.split(r"\s{2,}", line.rstrip())
            if len(parts) < 3:
                continue
            exact = "exact" in parts[2]
            rows[parts[0]] = Row(
                name=parts[0],
                value=float(parts[1].replace(" ", "").replace("...", "")),
                uncertainty=0.0 if exact else float(parts[2].replace(" ", "")),
                exact=exact,
                unit=parts[3] if len(parts) > 3 else "",
            )
    return rows
