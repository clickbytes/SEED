"""Control objects, chosen so that naive composition must fail.

Every numeric value below is a placeholder of the right order of magnitude,
marked by ``sourced=False``. They are here to exercise the harness, not to
support any physical claim; see docs/methodology.md, "Data hygiene".

The set is built around three discriminations that a composition rule has to
get right, and that composition-by-summing-parts cannot:

1. diamond vs graphite -- identical composition, different bonding;
2. iron below vs above the Curie temperature -- identical composition and
   bonding, different order;
3. the neutron -- zero total charge, non-zero magnetic moment.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class PhysicalObject:
    """A control-set entry."""

    key: str
    name: str
    scale: str                       # particle | hadron | nucleus | atom | molecule | material
    #: composition as {component key: count}; empty for elementary objects
    composition: dict[str, float] = field(default_factory=dict)
    #: structural / state descriptors a signature may use as input
    structure: dict[str, object] = field(default_factory=dict)
    #: properties to be predicted, never supplied as input
    targets: dict[str, float] = field(default_factory=dict)
    sourced: bool = False
    notes: str = ""


#: magnetic moments in units of the nuclear magneton where stated in notes;
#: masses in kg; binding energies in J. Placeholders.
CONTROL_OBJECTS: dict[str, PhysicalObject] = {
    "electron": PhysicalObject(
        key="electron", name="electron", scale="particle",
        structure={"charge_e": -1, "spin": 0.5, "elementary": True},
        targets={"mass_kg": 9.109e-31, "magnetic_moment_mu_B": -1.00116},
        notes="magnetic moment in Bohr magnetons; sign convention matters",
    ),
    "proton": PhysicalObject(
        key="proton", name="proton", scale="hadron",
        composition={"up": 2, "down": 1},
        structure={"charge_e": 1, "spin": 0.5, "confined": True},
        targets={"mass_kg": 1.6726e-27, "magnetic_moment_mu_N": 2.7928},
        notes="mass is dominated by QCD binding, not by quark masses: the "
              "hardest single test for an additive composition rule",
    ),
    "neutron": PhysicalObject(
        key="neutron", name="neutron", scale="hadron",
        composition={"up": 1, "down": 2},
        structure={"charge_e": 0, "spin": 0.5, "confined": True},
        targets={"mass_kg": 1.6749e-27, "magnetic_moment_mu_N": -1.9130},
        notes="zero total charge, non-zero magnetic moment",
    ),
    "hydrogen_atom": PhysicalObject(
        key="hydrogen_atom", name="hydrogen atom (ground state)", scale="atom",
        composition={"proton": 1, "electron": 1},
        structure={"charge_e": 0, "Z": 1, "state": "1s"},
        targets={"binding_energy_J": 2.1799e-18},
    ),
    "iron_atom": PhysicalObject(
        key="iron_atom", name="iron atom", scale="atom",
        composition={"proton": 26, "neutron": 30, "electron": 26},
        structure={"Z": 26, "A": 56, "config": "[Ar]3d6 4s2"},
        targets={"mass_kg": 9.273e-26},
    ),
    "h2_molecule": PhysicalObject(
        key="h2_molecule", name="H2", scale="molecule",
        composition={"hydrogen_atom": 2},
        structure={"bond": "covalent", "bond_order": 1, "geometry": "linear"},
        targets={"binding_energy_J": 7.24e-19, "magnetic_moment_mu_B": 0.0},
    ),
    "diamond": PhysicalObject(
        key="diamond", name="diamond", scale="material",
        composition={"carbon_atom": 1},
        structure={"lattice": "cubic_sp3", "coordination": 4, "band_gap_eV": 5.47},
        targets={"conductivity_S_per_m": 1e-13, "hardness_mohs": 10.0},
        notes="same composition as graphite",
    ),
    "graphite": PhysicalObject(
        key="graphite", name="graphite", scale="material",
        composition={"carbon_atom": 1},
        structure={"lattice": "hexagonal_sp2", "coordination": 3, "band_gap_eV": 0.0},
        targets={"conductivity_S_per_m": 3e5, "hardness_mohs": 1.5},
        notes="same composition as diamond; differs only in bonding geometry",
    ),
    "iron_ferromagnetic": PhysicalObject(
        key="iron_ferromagnetic", name="iron at 300 K", scale="material",
        composition={"iron_atom": 1},
        structure={"lattice": "bcc", "T_K": 300.0, "order": "ferromagnetic"},
        targets={"spontaneous_magnetisation_A_per_m": 1.7e6},
        notes="below the Curie point (~1043 K)",
    ),
    "iron_paramagnetic": PhysicalObject(
        key="iron_paramagnetic", name="iron at 1200 K", scale="material",
        composition={"iron_atom": 1},
        structure={"lattice": "bcc", "T_K": 1200.0, "order": "paramagnetic"},
        targets={"spontaneous_magnetisation_A_per_m": 0.0},
        notes="above the Curie point: same composition, no spontaneous order",
    ),
}

#: pairs that differ in state or structure but not in composition
DISCRIMINATION_PAIRS: tuple[tuple[str, str, str], ...] = (
    ("diamond", "graphite", "bonding geometry"),
    ("iron_ferromagnetic", "iron_paramagnetic", "thermal state / magnetic order"),
)
