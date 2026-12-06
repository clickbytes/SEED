"""ATLAS line of work: multi-scale signatures of physical objects.

Status: scaffolding plus one deliberately weak baseline. Nothing here claims
that a universal signature exists.

The useful content at this stage is negative: :mod:`seed.atlas.composition`
implements the additive baseline (a compound's properties are the sum of its
parts'), and :mod:`seed.atlas.control_set` holds objects chosen because that
baseline must fail on them -- same composition, different properties. Any
proposed signature has to beat the baseline on exactly those cases, and the
harness reports when it does not.
"""

from .signature import Feature, Signature, SignatureSpec
from .composition import CompositionOperator, AdditiveComposition
from .control_set import CONTROL_OBJECTS, PhysicalObject

__all__ = [
    "Feature",
    "Signature",
    "SignatureSpec",
    "CompositionOperator",
    "AdditiveComposition",
    "CONTROL_OBJECTS",
    "PhysicalObject",
]
