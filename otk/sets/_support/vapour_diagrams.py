"""What the tube-pressure, stomatal-pore, weather, hormone-curve and hormone-profile plates show.

Drawn by ``otk.pictures.vapour_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

#: Tubes: (tissue, pressure in megapascals).
PRESSURES = {"phloem_leaf": ("phloem", 1.4), "phloem_root": ("phloem", 0.6), "xylem_noon": ("xylem", -1.2), "xylem_night": ("xylem", 0.1)}
#: Guard cells: (pore open, where potassium goes, abscisic acid there).
PORES = {"open": (True, "stays in", False), "opening": (True, "in", False), "dry": (False, "out", True), "night": (False, "stays out", False)}
#: Leaves: (air in degrees Celsius, humidity in per cent, share of the pores open).
WEATHER = {"dawn_rain": (24, 98, 0.5), "noon_sun": (38, 40, 1.0), "drought_cam": (38, 30, 0.0), "dusk": (29, 70, 0.3)}
CYCLE = ("lh", "fsh", "estrogen", "progesterone")
#: Hormone levels, 0 to 4: LH, FSH, estrogen, progesterone, hCG.
PROFILES = {"pregnant": (0, 0, 4, 4, 3), "midcycle": (4, 2, 3, 0, 0), "after_release": (1, 1, 2, 3, 0), "menopause": (4, 4, 0, 0, 0)}


def drying(name: str) -> float:
    """Pull of the air on a leaf's water, in kilopascals, times the share of open pores."""
    warm, damp, pores = WEATHER[name]
    return 0.6108 * math.exp(17.27 * warm / (warm + 237.3)) * (1 - damp / 100) * pores


PRESSURE_PANELS = balanced("tube_pressures", tuple(PRESSURES))
PORE_PANELS = balanced("pore_states", tuple(PORES))
WEATHER_PANELS = balanced("weather_leaves", tuple(WEATHER))
CYCLE_PLATES = balanced("cycle_curves", CYCLE)
PROFILE_PANELS = balanced("hormone_profiles", tuple(PROFILES))
