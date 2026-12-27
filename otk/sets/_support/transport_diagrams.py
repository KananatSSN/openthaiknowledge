"""What the sap-flow, nutrient, transpiration, onion-cell and potato plates show.

Drawn by ``otk.pictures.transport_pictures``. A question reads its answer from the same
spec the picture is drawn from. The numbers are illustrative, not measurements.
"""

from __future__ import annotations

import math

from .process_diagrams import marked

SAP_STEPS = ("load", "water_in", "flow", "unload")
NUTRIENTS = ("nitrogen", "sulfur", "phosphorus", "magnesium")
WATER_LOSS = ("windy_tree", "humid_tree", "dry_tree", "cam_orchid")

#: Solution outside an onion cell, in osmoles per litre; the cell's own sap is 0.30.
CELL_SAP = 0.30
ONION_BATHS = {"dilute": 0.006, "matching": 0.30, "strong": 0.50, "very_strong": 1.00}

#: Sucrose round a potato strip, in moles per litre.
POTATO_BATHS = {"water": 0.0, "weak": 0.2, "medium": 0.4, "strong": 0.6}


def water_loss(name: str, hour: float) -> float:
    """Transpiration at a clock hour, in relative units."""
    day = math.sin(math.pi * (hour - 6) / 12) if 6 < hour < 18 else 0.0
    if name == "cam_orchid":                # pores open at night
        return 0.2 + 1.9 / (1 + math.exp(-1.6 * (abs(hour - 12) - 6.5)))
    if name == "dry_tree":                  # pores partly shut at midday
        return 0.3 + 7.0 * day - 3.6 * math.exp(-0.5 * ((hour - 12.6) / 1.5) ** 2)
    return 0.3 + {"windy_tree": 9.2, "humid_tree": 1.7}[name] * day


def protoplast_share(bath: str) -> float:
    """The protoplast's share of its full volume once water has stopped moving."""
    return min(1.0, CELL_SAP / ONION_BATHS[bath])


def potato_mass(bath: str) -> float:
    """Grams after two hours, for a strip that weighed 5.00 g."""
    return round(5 * (1.12 - 0.44 * POTATO_BATHS[bath]), 2)


SAP_PLATES = marked("sap_flow", SAP_STEPS)
NUTRIENT_PANELS = marked("nutrient_shortage", NUTRIENTS)
WATER_LOSS_GRAPHS = marked("water_loss_day", WATER_LOSS)
ONION_PANELS = marked("onion_cells", tuple(ONION_BATHS))
POTATO_PANELS = marked("potato_strips", tuple(POTATO_BATHS))
