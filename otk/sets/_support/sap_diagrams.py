"""What the root-route, phloem-flow, germination, day-length and plant-movement plates show.

Drawn by ``otk.pictures.sap_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROOT_ROUTE = ("pump", "plasmodesma", "wall_path", "casparian")
PHLOEM_FLOW = ("loading", "high_end", "low_end", "xylem")
#: Seeds sprouted in each dish of twenty.
SEEDS_PER_DISH = 20
DISHES = {"water": 17, "aba": 4, "ga": 19, "both": 12}
#: Lit stretches of the day, in hours from 06:00; a flash lasts 15 minutes.
DAYS = {"short": ((0, 11),), "long": ((0, 16),), "flash": ((0, 11), (17.4, 17.65)), "evening_lamp": ((0, 11), (11, 14))}
MOVEMENTS = ("trap", "tendril", "root", "shoot")


def longest_night(kind: str) -> float:
    """Longest unbroken darkness in 24 hours."""
    lit = DAYS[kind]
    gaps = [b[0] - a[1] for a, b in zip(lit, lit[1:])]
    return max([*gaps, 24 - lit[-1][1] + lit[0][0]])


ROUTE_PLATES = balanced("root_route", ROOT_ROUTE)
FLOW_PLATES = balanced("phloem_flow", PHLOEM_FLOW)
DISH_PANELS = balanced("germination_dishes", tuple(DISHES))
DAY_PANELS = balanced("day_lengths", tuple(DAYS))
MOVEMENT_PANELS = balanced("stimulus_movements", MOVEMENTS)
