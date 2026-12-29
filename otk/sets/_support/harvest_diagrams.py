"""What the thylakoid, day-and-night, iodine, carbon dioxide and sap plates show.

Drawn by ``otk.pictures.harvest_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

import math

from .molecule_diagrams import balanced

TRAFFIC = ("splitting", "synthase", "reducing", "fixing")
#: Net carbon dioxide taken up every two hours from midnight; below zero it is given off.
HOURS = {"bean": (-3, -3, -3, 1, 9, 13, 10, 13, 9, 1, -3, -3, -3), "maize": (-3, -3, -3, 3, 15, 23, 27, 25, 17, 4, -3, -3, -3),
         "cactus": (8, 9, 8, 5, 1, 0, 0, 0, 0, 1, 4, 7, 8), "root": (-3, -3, -3, -3, -3, -4, -4, -4, -3, -3, -3, -3, -3)}
#: Potato samples: share of the surface that iodine turns blue-black.
IODINE = {"tuber": 1.0, "young_tip": 0.0, "old_leaf": 0.9, "half_covered": 0.45}
#: Points on two curves: (kind of plant, carbon dioxide in ppm).
POINTS = {"c4_low": ("C4", 320), "c3_low": ("C3", 320), "c4_high": ("C4", 700), "c3_high": ("C3", 700)}
#: Saps: what they hold most of, besides water.
SAPS = {"phloem": "sucrose", "xylem": "mineral ions", "tuber_cell": "starch", "nectar": "glucose and fructose"}


def rate(kind: str, ppm: float) -> float:
    """Shape of photosynthesis against carbon dioxide, in micromoles per square metre a second."""
    if kind == "C4":
        return 30 * (1 - math.exp(-ppm / 130))
    return max(0.0, 37 * (1 - math.exp(-(ppm - 50) / 290)))


TRAFFIC_PLATES = balanced("thylakoid_traffic", TRAFFIC)
HOUR_PANELS = balanced("gas_by_hour", tuple(HOURS))
IODINE_PANELS = balanced("iodine_tests", tuple(IODINE))
POINT_PLATES = balanced("co2_curves", tuple(POINTS))
SAP_PANELS = balanced("sap_contents", tuple(SAPS))
