"""SI dimensional algebra.

A dimension is an exponent vector over the seven SI base dimensions.
Exponents are exact rationals, so sqrt / cube-root combinations
(Planck units, for example) stay exact.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable, Mapping

#: Order of the exponent vector.
BASE: tuple[str, ...] = ("M", "L", "T", "I", "Theta", "N", "J")

_PRETTY = {
    "M": "kg",
    "L": "m",
    "T": "s",
    "I": "A",
    "Theta": "K",
    "N": "mol",
    "J": "cd",
}


@dataclass(frozen=True, slots=True)
class Dimension:
    """Exponent vector over :data:`BASE`."""

    exponents: tuple[Fraction, ...]

    def __post_init__(self) -> None:
        if len(self.exponents) != len(BASE):
            raise ValueError(f"expected {len(BASE)} exponents, got {len(self.exponents)}")

    # -- construction ---------------------------------------------------
    @classmethod
    def of(cls, **kwargs: int | float | str | Fraction) -> "Dimension":
        """``Dimension.of(M=1, L=2, T=-2)``; unspecified bases are zero."""
        unknown = set(kwargs) - set(BASE)
        if unknown:
            raise ValueError(f"unknown base dimension(s): {sorted(unknown)}")
        return cls(tuple(Fraction(kwargs.get(b, 0)) for b in BASE))

    @classmethod
    def dimensionless(cls) -> "Dimension":
        return cls(tuple(Fraction(0) for _ in BASE))

    # -- algebra --------------------------------------------------------
    def __mul__(self, other: "Dimension") -> "Dimension":
        return Dimension(tuple(a + b for a, b in zip(self.exponents, other.exponents)))

    def __truediv__(self, other: "Dimension") -> "Dimension":
        return Dimension(tuple(a - b for a, b in zip(self.exponents, other.exponents)))

    def __pow__(self, power: int | float | Fraction) -> "Dimension":
        p = Fraction(power)
        return Dimension(tuple(a * p for a in self.exponents))

    # -- queries --------------------------------------------------------
    @property
    def is_dimensionless(self) -> bool:
        return all(e == 0 for e in self.exponents)

    def as_dict(self) -> dict[str, Fraction]:
        return {b: e for b, e in zip(BASE, self.exponents) if e != 0}

    def __str__(self) -> str:
        parts = self.as_dict()
        if not parts:
            return "1"
        out = []
        for base, exp in parts.items():
            unit = _PRETTY[base]
            out.append(unit if exp == 1 else f"{unit}^{exp}")
        return "*".join(out)

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"Dimension({self})"


DIMENSIONLESS = Dimension.dimensionless()

#: Named dimensions used by the symbol registry.
NAMED: Mapping[str, Dimension] = {
    "dimensionless": DIMENSIONLESS,
    "mass": Dimension.of(M=1),
    "length": Dimension.of(L=1),
    "time": Dimension.of(T=1),
    "current": Dimension.of(I=1),
    "temperature": Dimension.of(Theta=1),
    "amount": Dimension.of(N=1),
    "velocity": Dimension.of(L=1, T=-1),
    "acceleration": Dimension.of(L=1, T=-2),
    "momentum": Dimension.of(M=1, L=1, T=-1),
    "force": Dimension.of(M=1, L=1, T=-2),
    "energy": Dimension.of(M=1, L=2, T=-2),
    "power": Dimension.of(M=1, L=2, T=-3),
    "pressure": Dimension.of(M=1, L=-1, T=-2),
    "action": Dimension.of(M=1, L=2, T=-1),
    "angular_momentum": Dimension.of(M=1, L=2, T=-1),
    "frequency": Dimension.of(T=-1),
    "angular_frequency": Dimension.of(T=-1),
    "mass_density": Dimension.of(M=1, L=-3),
    "energy_density": Dimension.of(M=1, L=-1, T=-2),
    "charge": Dimension.of(I=1, T=1),
    "electric_field": Dimension.of(M=1, L=1, T=-3, I=-1),
    "magnetic_flux_density": Dimension.of(M=1, T=-2, I=-1),
    "magnetic_moment": Dimension.of(L=2, I=1),
    "entropy": Dimension.of(M=1, L=2, T=-2, Theta=-1),
    "permittivity": Dimension.of(M=-1, L=-3, T=4, I=2),
    "permeability": Dimension.of(M=1, L=1, T=-2, I=-2),
    "gravitational_constant": Dimension.of(M=-1, L=3, T=-2),
    "curvature": Dimension.of(L=-2),
    "area": Dimension.of(L=2),
    "volume": Dimension.of(L=3),
}


def named(name: str) -> Dimension:
    try:
        return NAMED[name]
    except KeyError:  # pragma: no cover - misuse guard
        raise KeyError(f"unknown named dimension {name!r}") from None


def matrix(dimensions: Iterable[Dimension]) -> list[list[Fraction]]:
    """Dimension matrix: one row per base dimension, one column per quantity."""
    cols = [d.exponents for d in dimensions]
    return [[col[i] for col in cols] for i in range(len(BASE))]
