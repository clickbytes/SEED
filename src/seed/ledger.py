"""Parameter ledger and dependency graph.

Answers two questions the corpus cannot: *which numbers are independent
inputs*, and *what is composed from what, verified to what precision*.

Roots of the graph (nodes with no verified parents) are, by definition, the
current candidates for the seed. Edges carry the precision to which the
composition has been checked against measurement, so a relabelling (zero
checkable relations) is distinguishable from a real reduction.

Basis choice matters: "26 inputs" is the usual Standard Model count in one
basis (couplings, masses, mixing). Another basis (say, Yukawa couplings
instead of masses) has the same count. Relations like the Rydberg ones are
basis independent; counts of "independent" are not. The ledger states the
basis it uses.

Values here are for orientation. Where ``codata`` names a row of the CODATA
listing the value is read from it; everything else is marked ``sourced=False``
and must be replaced from the PDG before any numeric claim (roadmap stage 3).
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum

from .codata import Row


class Status(str, Enum):
    INDEPENDENT = "independent"     # an input of the chosen basis
    DERIVED = "derived"             # follows from verified parents
    CONVENTIONAL = "conventional"   # fixed by the definition of the unit system


class Link(str, Enum):
    DEFINITION = "definition"       # same thing rewritten: no checkable content
    RELATION = "relation"           # a checkable relation among measured numbers
    RELABELLING = "relabelling"     # inputs renamed one-for-one: nothing explained


@dataclass(frozen=True)
class Node:
    name: str
    description: str
    status: Status
    parents: tuple[str, ...] = ()
    link: Link | None = None
    #: relative precision to which the composition is verified (None: not stated)
    verified_to: float | None = None
    #: hypotheses: if these held the node would become derived
    proposed_parents: tuple[str, ...] = ()
    proposed_note: str = ""
    value: float | None = None
    unit: str = ""
    rel_uncertainty: float | None = None
    scale: str = ""                 # energy scale / scheme of the value
    codata: str = ""                # CODATA row to read the value from
    sourced: bool = False
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


class Ledger:
    def __init__(self) -> None:
        self._nodes: dict[str, Node] = {}

    def add(self, node: Node) -> Node:
        if node.name in self._nodes:
            raise ValueError(f"duplicate node {node.name!r}")
        self._nodes[node.name] = node
        return node

    def __getitem__(self, name: str) -> Node:
        return self._nodes[name]

    def __iter__(self):
        return iter(self._nodes.values())

    def __len__(self) -> int:
        return len(self._nodes)

    def with_status(self, status: Status) -> list[Node]:
        return [n for n in self if n.status is status]

    def is_root(self, node: Node, include_proposed: bool = False) -> bool:
        if node.status is Status.CONVENTIONAL:
            return False
        if node.parents:
            return False
        return not (include_proposed and node.proposed_parents)

    def roots(self, include_proposed: bool = False, tag: str | None = None) -> list[Node]:
        out = [n for n in self if self.is_root(n, include_proposed)]
        return [n for n in out if tag in n.tags] if tag else out

    def explained(self) -> list[Node]:
        """Derived nodes whose link carries checkable content."""
        return [n for n in self if n.status is Status.DERIVED and n.link is Link.RELATION]

    def ancestors(self, name: str) -> set[str]:
        seen: set[str] = set()
        stack = list(self[name].parents)
        while stack:
            p = stack.pop()
            if p not in seen:
                seen.add(p)
                stack.extend(self[p].parents)
        return seen

    def fill_from_codata(self, rows: dict[str, Row]) -> "Ledger":
        """Return a copy with values and uncertainties read from CODATA rows."""
        out = Ledger()
        for n in self:
            if n.codata and n.codata in rows:
                r = rows[n.codata]
                n = replace(n, value=r.value, unit=r.unit or n.unit,
                            rel_uncertainty=r.relative_uncertainty if not r.exact else 0.0,
                            sourced=True)
            out.add(n)
        return out

    def check(self) -> list[str]:
        problems: list[str] = []
        for n in self:
            for p in n.parents + n.proposed_parents:
                if p not in self._nodes:
                    problems.append(f"{n.name}: unknown parent {p!r}")
            if n.status is Status.DERIVED and not n.parents:
                problems.append(f"{n.name}: derived without parents")
            if n.status is Status.DERIVED and n.link is None:
                problems.append(f"{n.name}: derived without a link kind")
            if n.status is Status.INDEPENDENT and n.parents:
                problems.append(f"{n.name}: independent but has parents")
            if n.status is Status.CONVENTIONAL and n.parents:
                problems.append(f"{n.name}: conventional but has parents")
            if n.value is not None and not n.sourced and not n.note:
                problems.append(f"{n.name}: unsourced value needs a note")
        for n in self:
            try:
                if n.name in self.ancestors(n.name):
                    problems.append(f"{n.name}: cycle")
            except KeyError:
                pass
        return problems


def _unsourced(**kw) -> dict:
    return dict(sourced=False, note="orientation value, replace from PDG before use", **kw)


def build() -> Ledger:
    """The ledger in the basis: couplings, masses, mixing (Dirac neutrinos)."""
    L = Ledger()
    I, D, C = Status.INDEPENDENT, Status.DERIVED, Status.CONVENTIONAL

    # ---- unit system: fixed by definition, not by physics ------------------
    for name, desc in (("c", "speed of light"), ("h", "Planck constant"),
                       ("k_B", "Boltzmann constant"), ("e", "elementary charge")):
        L.add(Node(name, desc, C, note="exact by SI definition (2019); a statement about units"))

    # ---- Standard Model inputs (26), basis: couplings, masses, mixing ------
    L.add(Node("alpha", "fine-structure constant", I, codata="fine-structure constant",
               scale="low-energy (Thomson) limit", tags=("sm", "gauge")))
    L.add(Node("sin2_thetaW", "weak mixing angle, sin^2", I, codata="weak mixing angle",
               scale="on-shell, ~M_Z", tags=("sm", "gauge")))
    L.add(Node("alpha_s", "strong coupling", I, value=0.118, rel_uncertainty=0.01,
               scale="M_Z, MS-bar", tags=("sm", "gauge"), **_unsourced()))
    for name, row in (("m_e", "electron mass energy equivalent in MeV"),
                      ("m_mu", "muon mass energy equivalent in MeV"),
                      ("m_tau", "tau energy equivalent")):
        L.add(Node(name, f"charged lepton mass ({name[2:]})", I, codata=row, unit="MeV",
                   tags=("sm", "mass", "lepton")))
    for name, val, unc, scheme in (
        ("m_u", 2.16, 0.07, "2 GeV, MS-bar"), ("m_d", 4.67, 0.07, "2 GeV, MS-bar"),
        ("m_s", 93.4, 0.08, "2 GeV, MS-bar"), ("m_c", 1270.0, 0.02, "m_c, MS-bar"),
        ("m_b", 4180.0, 0.01, "m_b, MS-bar"), ("m_t", 172690.0, 0.002, "direct measurement"),
    ):
        L.add(Node(name, f"quark mass ({name[2:]})", I, value=val, unit="MeV",
                   rel_uncertainty=unc, scale=scheme, tags=("sm", "mass", "quark"), **_unsourced()))
    for name, val, unit in (("theta12_CKM", 13.04, "deg"), ("theta23_CKM", 2.38, "deg"),
                            ("theta13_CKM", 0.201, "deg"), ("delta_CKM", 65.5, "deg")):
        L.add(Node(name, f"quark mixing parameter ({name})", I, value=val, unit=unit,
                   tags=("sm", "mixing", "quark"), **_unsourced()))
    L.add(Node("v_higgs", "Higgs vacuum expectation value", I, unit="GeV",
               tags=("sm", "higgs"), note="v = (sqrt(2) G_F)^(-1/2) = 246.22 GeV"))
    L.add(Node("m_H", "Higgs mass", I, value=125.25, unit="GeV", rel_uncertainty=0.0005,
               tags=("sm", "higgs"), **_unsourced()))
    L.add(Node("theta_QCD", "strong CP angle", I, unit="rad", tags=("sm",),
               note="experimentally |theta| < ~1e-10 (neutron EDM); a bound, not a value"))
    for i in (1, 2, 3):
        L.add(Node(f"m_nu{i}", f"neutrino mass {i}", I, unit="eV", tags=("sm", "mass", "neutrino"),
                   note="only mass-squared differences measured; absolute scale unknown"))
    for name in ("theta12_PMNS", "theta23_PMNS", "theta13_PMNS", "delta_PMNS"):
        L.add(Node(name, f"lepton mixing parameter ({name})", I, tags=("sm", "mixing", "neutrino"),
                   note="measured; values to be filled from PDG"))

    # ---- outside the Standard Model ---------------------------------------
    L.add(Node("G", "Newtonian constant of gravitation", I, codata="Newtonian constant of gravitation",
               tags=("outside_sm", "gravity")))
    L.add(Node("Lambda_cosmo", "cosmological constant", I, tags=("outside_sm", "gravity"),
               note="Lambda * l_Planck^2 ~ 2.9e-122; value not entered"))

    # ---- derived: electroweak ---------------------------------------------
    L.add(Node("G_F", "Fermi constant", D, parents=("v_higgs",), link=Link.DEFINITION,
               codata="Fermi coupling constant", note="G_F = 1/(sqrt(2) v^2) up to radiative corrections"))
    L.add(Node("M_Z", "Z boson mass", D, parents=("alpha", "sin2_thetaW", "v_higgs"), link=Link.RELATION,
               unit="GeV", note="M_Z = (v/2) sqrt(g^2 + g'^2), g and g' from alpha and sin^2 theta_W"))
    L.add(Node("M_W", "W boson mass", D, parents=("M_Z", "sin2_thetaW"), link=Link.RELATION,
               verified_to=3e-4, unit="GeV", codata="W to Z mass ratio",
               note="tree: M_W = M_Z cos(theta_W); full calculation agrees to ~0.03% "
                    "(experiments/2026-12-06-directions, output-composite-parameters.txt; "
                    "literature inputs unverified)"))
    for f in ("e", "mu", "tau", "u", "d", "s", "c", "b", "t"):
        L.add(Node(f"y_{f}", f"Yukawa coupling ({f})", D, parents=(f"m_{f}", "v_higgs"),
                   link=Link.RELABELLING, tags=("yukawa",),
                   note="y = sqrt(2) m / v: renames the mass, explains nothing"))

    # ---- derived: atomic constants (verified to the CODATA precision) -----
    atomic = (
        ("hbar", "reduced Planck constant", ("h",), "reduced Planck constant", Link.DEFINITION),
        ("epsilon_0", "vacuum permittivity", ("alpha", "e", "h", "c"), "vacuum electric permittivity", Link.RELATION),
        ("mu_0", "vacuum permeability", ("alpha", "e", "h", "c"), "vacuum mag. permeability", Link.RELATION),
        ("R_inf", "Rydberg constant", ("alpha", "m_e", "h", "c"), "Rydberg constant", Link.RELATION),
        ("a_0", "Bohr radius", ("alpha", "m_e", "h", "c"), "Bohr radius", Link.RELATION),
        ("E_h", "Hartree energy", ("alpha", "m_e", "c"), "Hartree energy in eV", Link.RELATION),
        ("r_e", "classical electron radius", ("alpha", "m_e", "h", "c"), "classical electron radius", Link.RELATION),
        ("lambda_C", "electron Compton wavelength", ("m_e", "h", "c"), "Compton wavelength", Link.DEFINITION),
        ("mu_B", "Bohr magneton", ("e", "h", "m_e"), "Bohr magneton", Link.DEFINITION),
        ("sigma_SB", "Stefan-Boltzmann constant", ("k_B", "h", "c"), "Stefan-Boltzmann constant", Link.RELATION),
    )
    for name, desc, parents, row, link in atomic:
        L.add(Node(name, desc, D, parents=parents, link=link, codata=row,
                   note="composition; precision shown is the CODATA uncertainty of the value"))
    L.add(Node("g_e", "electron g factor", D, parents=("alpha",), link=Link.RELATION,
               codata="electron g factor", verified_to=1e-12,
               note="QED series in alpha; agreement with measurement depends on the alpha input; "
                    "verified_to is an approximate recollection, to be checked in prior-art pass"))

    # ---- derived: hadrons ---------------------------------------------------
    L.add(Node("m_p", "proton mass", D, parents=("alpha_s", "m_u", "m_d", "m_s", "m_c", "m_b", "m_t"),
               link=Link.RELATION, codata="proton mass energy equivalent in MeV", verified_to=0.02,
               note="~99% of the mass is QCD dynamics set by where alpha_s becomes large; "
                    "lattice QCD reproduces it at the percent level (recollection, to verify)"))
    L.add(Node("m_n", "neutron mass", D, parents=("alpha_s", "m_u", "m_d", "m_s", "m_c", "m_b", "m_t", "alpha"),
               link=Link.RELATION, codata="neutron mass energy equivalent in MeV", verified_to=0.02,
               note="as m_p, plus the u-d mass difference and electromagnetism"))
    L.add(Node("mu_pe", "proton-to-electron mass ratio", D, parents=("m_p", "m_e"), link=Link.DEFINITION,
               codata="proton-electron mass ratio", tags=("target",)))

    # ---- derived: gravity units ---------------------------------------------
    L.add(Node("m_Planck", "Planck mass", D, parents=("h", "c", "G"), link=Link.DEFINITION,
               note="sqrt(hbar c / G); dimensional combination, not a physical seed"))

    # ---- hypotheses, kept off the verified graph ---------------------------
    L = _with_proposals(L)
    return L


def _with_proposals(L: Ledger) -> Ledger:
    """Attach hypotheses: nodes that would stop being inputs if the claim held."""
    props = {
        "m_tau": (("m_e", "m_mu"), "Koide: Q = (sum m)/(sum sqrt m)^2 = 2/3; with CODATA 2022 masses Q = 0.6666605, predicted m_tau 1776.97 MeV vs 1776.86 +- 0.12 (0.9 sigma, iteration 103); no theory"),
        "theta12_CKM": (("m_d", "m_s"), "Cabibbo angle ~ sqrt(m_d/m_s); holds within ~5% (uncertainty-limited)"),
        "alpha_s": (("alpha", "sin2_thetaW"), "gauge unification (iteration 104, PDG 2024 inputs): with known particles the "
                                              "couplings miss by 4.9 in alpha^-1 (would need alpha_s ~0.075 vs 0.1180); with "
                                              "supersymmetric partners at 1-3 TeV (not observed) they meet, alpha_s 0.117-0.121"),
    }
    out = Ledger()
    for n in L:
        if n.name in props:
            parents, note = props[n.name]
            n = replace(n, proposed_parents=parents, proposed_note=note)
        out.add(n)
    return out
