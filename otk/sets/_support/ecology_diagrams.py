"""What the species-pair, age-structure, growth-curve, water-cycle and pyramid plates show.

Drawn by ``otk.pictures.ecology_pictures``. A question reads its answer from the same
spec the picture is drawn from. The numbers are illustrative, not measurements.
"""

from __future__ import annotations

import math

from .process_diagrams import marked

SPECIES_PAIRS = ("nodules", "orchid", "dodder", "crowding")

#: Percent of the whole population in each ten-year age group from 0-9 up: (males, females).
AGE_GROUPS = {
    "growing": ((15.3, 14.8), (11.7, 11.5), (8.5, 8.5), (6, 6), (4, 4.1), (2.6, 2.8), (1.3, 1.6), (0.5, 0.8)),
    "steady": ((7.4, 7.2), (7.4, 7.2), (7.3, 7.2), (7.1, 7.1), (6.9, 7), (6.2, 6.5), (4.6, 5.2), (2.4, 3.3)),
    "shrinking": ((3.6, 3.4), (4.3, 4.1), (5.2, 5), (6.3, 6.2), (7.8, 7.8), (8.6, 8.8), (7.5, 8), (5.6, 7.8)),
    "workers": ((4.4, 4.2), (4.6, 4.3), (15.5, 6.2), (16.8, 6.4), (9.8, 5.8), (5.8, 4.6), (3.5, 3.4), (2, 2.7)),
}

#: Logistic growth: carrying capacity, starting number, rate per unit of time.
CAPACITY, FOUNDERS, GROWTH = 1000.0, 20.0, 0.5
GROWTH_POINTS = {"early": 2.4, "fastest": 7.8, "slowing": 12.4, "level": 21.0}

WATER_STEPS = ("evaporation", "transpiration", "condensation", "precipitation")

#: Producer first: (unit, amount at each feeding level).
PYRAMIDS = {
    "rice_numbers": ("number", (1500000, 200000, 90, 1)),
    "tree_numbers": ("number", (1, 20000, 400, 3)),
    "plankton_mass": ("g/m²", (4, 21, 6, 1)),
    "energy": ("kJ/m²/year", (20000, 2000, 200, 20)),
}


def population(time: float) -> float:
    return CAPACITY / (1 + (CAPACITY / FOUNDERS - 1) * math.exp(-GROWTH * time))


def growth_rate(time: float) -> float:
    """New individuals per unit of time."""
    now = population(time)
    return GROWTH * now * (1 - now / CAPACITY)


SPECIES_PANELS = marked("species_pairs", SPECIES_PAIRS)
AGE_PANELS = marked("age_structure", tuple(AGE_GROUPS))
GROWTH_GRAPHS = marked("logistic_growth", tuple(GROWTH_POINTS))
WATER_CYCLES = marked("water_cycle_steps", WATER_STEPS)
PYRAMID_PANELS = marked("ecological_pyramids", tuple(PYRAMIDS))
