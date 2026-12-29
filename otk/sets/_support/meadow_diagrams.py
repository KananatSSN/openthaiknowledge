"""What the growth-curve, energy, cohort, desert-plant and burrow plates show.

Drawn by ``otk.pictures.meadow_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

RATE, LIMIT, START = 0.55, 100.0, 2.0
#: Points on two growth curves: (curve, time).
POINTS = {"early": ("free", 2.0), "late": ("free", 6.4), "middle": ("limited", 7.08), "full": ("limited", 14.0)}
#: Food of 200 J: (left in faeces, spent in respiration, built into the body).
BUDGETS = {"snake": (100, 65, 35), "bird": (40, 158, 2), "caterpillar": (120, 50, 30), "fish": (40, 118, 42)}
#: Survivors of 1000 at eleven equal steps of the longest life.
COHORTS = {
    "elephant": (1000, 970, 950, 930, 905, 870, 810, 690, 470, 190, 10),
    "songbird": (1000, 631, 398, 251, 158, 100, 63, 40, 25, 16, 10),
    "oyster": (1000, 60, 32, 24, 20, 17, 15, 13, 12, 11, 10),
    "moulting": (1000, 960, 930, 250, 240, 230, 60, 57, 54, 14, 10),
}
DESERT = ("cactus", "deep_root", "seed", "broad_leaf")
#: Holes counted in four squares, each two metres by two metres.
BURROWS = {"sparse": (3, 1, 2, 2), "middling": (5, 3, 4, 4), "busy": (6, 7, 5, 6), "crowded": (8, 9, 7, 8)}


def size(curve: str, time: float) -> float:
    """Population size at a time."""
    grown = START * math.exp(RATE * time)
    return grown if curve == "free" else LIMIT / (1 + (LIMIT / START - 1) * math.exp(-RATE * time))


def rabbits(name: str) -> float:
    """Rabbits in a square metre, when each pair digs four holes."""
    return sum(BURROWS[name]) / 16 * 2 / 4


GROWTH_POINT_PLATES = balanced("growth_points", tuple(POINTS))
BUDGET_PANELS = balanced("energy_budgets", tuple(BUDGETS))
COHORT_PANELS = balanced("cohort_bars", tuple(COHORTS))
DESERT_PANELS = balanced("desert_answers", DESERT)
BURROW_PANELS = balanced("burrow_quadrats", tuple(BURROWS))
