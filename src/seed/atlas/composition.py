"""Composition operators and the harness that tries to break them."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from .control_set import CONTROL_OBJECTS, DISCRIMINATION_PAIRS, PhysicalObject


class CompositionOperator(ABC):
    """``C(parts, relations) -> signature of the whole``.

    Implementations take the *structure* dictionaries of the parts plus the
    relation description of the whole, and return predicted target values.
    They must never read an object's own ``targets``.
    """

    name: str = "unnamed"

    @abstractmethod
    def predict(self, obj: PhysicalObject, library: dict[str, PhysicalObject]) -> dict[str, float]:
        """Predicted target values for ``obj``, keyed as in ``obj.targets``."""


class AdditiveComposition(CompositionOperator):
    """Baseline: extensive targets are the sum over components.

    Expected to fail on binding energy (it ignores the binding term by
    construction), on the neutron's magnetic moment, and on every
    discrimination pair, since it reads composition only. It exists so that no
    later model can be called successful merely for being non-trivial.
    """

    name = "additive"

    def predict(self, obj: PhysicalObject, library: dict[str, PhysicalObject]) -> dict[str, float]:
        out: dict[str, float] = {}
        if not obj.composition:
            return out
        for target in obj.targets:
            total = 0.0
            complete = True
            for part_key, count in obj.composition.items():
                part = library.get(part_key)
                if part is None or target not in part.targets:
                    complete = False
                    break
                total += count * part.targets[target]
            if complete:
                out[target] = total
        return out


@dataclass
class PredictionReport:
    operator: str
    predicted: dict[tuple[str, str], tuple[float, float]] = field(default_factory=dict)
    missing: list[tuple[str, str]] = field(default_factory=list)
    failed_discriminations: list[tuple[str, str, str, str]] = field(default_factory=list)
    passed_discriminations: list[tuple[str, str, str, str]] = field(default_factory=list)

    def relative_errors(self) -> dict[tuple[str, str], float]:
        out = {}
        for key, (pred, truth) in self.predicted.items():
            if truth == 0.0:
                out[key] = 0.0 if pred == 0.0 else float("inf")
            else:
                out[key] = abs(pred - truth) / abs(truth)
        return out

    def summary(self, tolerance: float = 0.05) -> str:
        errors = self.relative_errors()
        within = [k for k, v in errors.items() if v <= tolerance]
        lines = [
            f"operator: {self.operator}",
            f"  predictions attempted   {len(self.predicted)}",
            f"  within {tolerance:.0%}            {len(within)}",
            f"  no prediction possible  {len(self.missing)}",
            f"  discriminations failed  {len(self.failed_discriminations)}"
            f" / {len(self.failed_discriminations) + len(self.passed_discriminations)}",
        ]
        for (obj, target), err in sorted(errors.items(), key=lambda kv: -kv[1])[:8]:
            pred, truth = self.predicted[(obj, target)]
            lines.append(f"    {obj}.{target}: predicted {pred:.4g}, reference {truth:.4g}"
                         f" (relative error {err:.3g})")
        for a, b, what, target in self.failed_discriminations:
            lines.append(f"    cannot separate {a} from {b} on {target} (differ in {what})")
        return "\n".join(lines)


def evaluate(
    operator: CompositionOperator,
    library: dict[str, PhysicalObject] | None = None,
) -> PredictionReport:
    """Run ``operator`` over the control set and record where it fails."""
    library = library or CONTROL_OBJECTS
    report = PredictionReport(operator=operator.name)

    for obj in library.values():
        predicted = operator.predict(obj, library)
        for target, truth in obj.targets.items():
            if target in predicted:
                report.predicted[(obj.key, target)] = (predicted[target], truth)
            else:
                report.missing.append((obj.key, target))

    for a_key, b_key, what in DISCRIMINATION_PAIRS:
        a, b = library[a_key], library[b_key]
        shared = set(a.targets) & set(b.targets)
        for target in sorted(shared):
            pa = operator.predict(a, library).get(target)
            pb = operator.predict(b, library).get(target)
            differs_in_reality = a.targets[target] != b.targets[target]
            if not differs_in_reality:
                continue
            if pa is None or pb is None or pa == pb:
                report.failed_discriminations.append((a_key, b_key, what, target))
            else:
                report.passed_discriminations.append((a_key, b_key, what, target))

    return report
