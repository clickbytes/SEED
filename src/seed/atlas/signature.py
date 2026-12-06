"""Object signatures, with an enforced split between inputs and targets.

The concept note's main methodological risk for ATLAS is leakage: asking a
model to predict a magnetic moment while handing it that moment as an input
feature. :class:`SignatureSpec` makes the split explicit and
:meth:`SignatureSpec.check_leakage` refuses specs that violate it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping

from ..dimensions import Dimension


class Role(str, Enum):
    INPUT = "input"        # may be given to the model
    TARGET = "target"      # must be predicted, never supplied
    METADATA = "meta"      # bookkeeping only; never an input


@dataclass(frozen=True, slots=True)
class Feature:
    """One slot of a signature."""

    name: str
    dimension: Dimension
    role: Role
    description: str
    #: features that trivially determine this one; supplying them is leakage
    determined_by: tuple[str, ...] = ()
    notes: str = ""


class LeakageError(ValueError):
    """Raised when an input feature trivially determines a target."""


@dataclass
class SignatureSpec:
    """The feature schema of a signature family."""

    name: str
    features: tuple[Feature, ...]

    def by_role(self, role: Role) -> tuple[Feature, ...]:
        return tuple(f for f in self.features if f.role is role)

    def names(self) -> tuple[str, ...]:
        return tuple(f.name for f in self.features)

    def check_leakage(self) -> None:
        inputs = {f.name for f in self.by_role(Role.INPUT)}
        for target in self.by_role(Role.TARGET):
            overlap = inputs.intersection(target.determined_by)
            if overlap:
                raise LeakageError(
                    f"target {target.name!r} is determined by input(s) "
                    f"{sorted(overlap)}: remove them or demote the target"
                )
            if target.name in inputs:
                raise LeakageError(f"{target.name!r} is both an input and a target")


@dataclass
class Signature:
    """A concrete signature instance: feature values for one object."""

    spec: SignatureSpec
    values: dict[str, float | None] = field(default_factory=dict)

    def inputs(self) -> Mapping[str, float | None]:
        allowed = {f.name for f in self.spec.by_role(Role.INPUT)}
        return {k: v for k, v in self.values.items() if k in allowed}

    def targets(self) -> Mapping[str, float | None]:
        wanted = {f.name for f in self.spec.by_role(Role.TARGET)}
        return {k: v for k, v in self.values.items() if k in wanted}
