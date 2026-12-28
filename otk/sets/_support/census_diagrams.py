"""What the skeleton, survival, yeast-growth, orchard and partnership plates show.

Drawn by ``otk.pictures.census_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

SKELETONS = ("starfish", "crab", "earthworm", "fish")
SURVIVALS = ("late_loss", "steady_loss", "early_loss", "stepped_loss")
#: Point on the growth curve: hour.
YEAST_HOURS = {"slow_start": 2.0, "fastest": 7.5, "slowing": 11.0, "level": 17.0}
YEAST_LIMIT, YEAST_START, YEAST_RATE = 680, 10, 0.56
#: Animal of the orchard: (first year its number moves, direction).
ORCHARD = {"hawk": (0, 1), "lizard": (1, -1), "ladybird": (2, 1), "mealybug": (3, -1)}
PARTNERSHIPS = ("egret_buffalo", "lichen", "ant_acacia", "termite_gut")


def survivors(kind: str, age: float) -> float:
    """Of 1,000 born, how many still live at ``age`` (% of the longest life)."""
    x = age / 100
    if kind == "late_loss":
        return 1000 * 10 ** (-0.12 * x - 2.88 * x ** 9)
    if kind == "steady_loss":
        return 1000 * 10 ** (-3 * x)
    if kind == "early_loss":
        return 1000 * 10 ** (-2.55 * (1 - math.exp(-x / 0.05)) - 0.45 * x)
    steps = sum(1 / (1 + math.exp(-(x - middle) / 0.012)) for middle in (0.2, 0.48, 0.76))
    return 1000 * 10 ** (-0.72 * steps - 0.84 * x ** 14)


def yeast(hour: float) -> float:
    """Yeast cells after ``hour`` hours of logistic growth."""
    return YEAST_LIMIT / (1 + (YEAST_LIMIT / YEAST_START - 1) * math.exp(-YEAST_RATE * hour))


def yeast_rate(hour: float) -> float:
    """dN/dt, cells an hour."""
    cells = yeast(hour)
    return YEAST_RATE * cells * (1 - cells / YEAST_LIMIT)


FRAME_PANELS = balanced("skeleton_kinds", SKELETONS)
SURVIVAL_GRAPHS = balanced("survival_curves", SURVIVALS)
YEAST_GRAPHS = balanced("yeast_growth", tuple(YEAST_HOURS))
ORCHARD_GRAPHS = balanced("orchard_cascade", tuple(ORCHARD))
PARTNERSHIP_PANELS = balanced("close_partners", PARTNERSHIPS)
