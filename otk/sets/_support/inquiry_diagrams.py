"""What the report, IL-2 well, design-step, element-share and glucose-uptake plates show.

Drawn by ``otk.pictures.inquiry_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: The notebook: plant height (cm) for each dose of fertiliser.
NOTEBOOK = {0: 2, 1: 4, 2: 5, 3: 7, 4: 3, 5: 9}
#: The points each report prints.
REPORTS = {
    "honest": NOTEBOOK,
    "dropped": {dose: high for dose, high in NOTEBOOK.items() if dose != 4},
    "altered": {**NOTEBOOK, 4: 8},
    "invented": {**NOTEBOOK, 6: 10, 7: 11},
}
#: Two wells of white blood cells: (IL-2 in IU/mL, °C, hours) of each.
WELLS = {
    "fair": ((0, 37, 48), (100, 37, 48)),
    "no_control": ((100, 37, 48), (100, 37, 48)),
    "time_differs": ((0, 37, 24), (100, 37, 48)),
    "heat_differs": ((0, 25, 48), (100, 37, 48)),
}
DESIGN_STEPS = ("gather", "plan", "test", "present")
_MASS = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "P": 30.974, "S": 32.06}
#: Atoms in a repeat of starch, in tristearin, in human serum albumin, and in one of each DNA nucleotide.
FORMULAS = {
    "carbohydrate": {"C": 6, "H": 10, "O": 5},
    "fat": {"C": 57, "H": 110, "O": 6},
    "protein": {"C": 2932, "H": 4614, "N": 780, "O": 898, "S": 39},
    "nucleic_acid": {"C": 39, "H": 49, "N": 15, "O": 24, "P": 4},
}


def shares(kind: str) -> dict[str, float]:
    """Percent of the mass that each element makes up."""
    parts = {atom: count * _MASS[atom] for atom, count in FORMULAS[kind].items()}
    return {atom: 100 * mass / sum(parts.values()) for atom, mass in parts.items()}


#: Uptake: (greatest rate, glucose at half of it); the lipid alone lets glucose through in proportion.
CARRIERS = {"carrier": (100, 2), "twice_carriers": (200, 2), "competitor": (100, 12)}
UPTAKES = ("carrier", "twice_carriers", "competitor", "lipid_only")


def uptake(kind: str, glucose: float) -> float:
    """Rate of glucose entry (% of a normal cell's greatest rate) at ``glucose`` mM outside."""
    if kind == "lipid_only":
        return 0.6 * glucose
    top, half = CARRIERS[kind]
    return top * glucose / (half + glucose)


REPORT_PANELS = balanced("report_graphs", tuple(REPORTS))
WELL_PANELS = balanced("il2_wells", tuple(WELLS))
DESIGN_PANELS = balanced("design_steps", DESIGN_STEPS)
ELEMENT_PANELS = balanced("element_shares", tuple(FORMULAS))
UPTAKE_GRAPHS = balanced("glucose_uptake", UPTAKES)
