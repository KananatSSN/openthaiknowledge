"""Experiment 2: d/R จากจุดตัดแกน theta ของกราฟ a กับ theta หารด้วย k."""

from math import asin, cos, radians

from ._rolling import accelerations, fit, rail_factor
from .q39 import SOURCE_ANGLES, SOURCE_TIMES


def solve(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, radius_cm=1.47, spacing_cm=2.5):
    slope, intercept = fit([radians(a) for a in angles_deg], accelerations(times, distance_cm))
    return -intercept / slope / rail_factor(radius_cm, spacing_cm)


def check(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, radius_cm=1.47, spacing_cm=2.5):
    # Root of the numpy line by bisection; k as 1/cos of the contact half-angle.
    import numpy as np

    slope, intercept = np.polyfit(np.radians(angles_deg), 2 * distance_cm / 100 / np.asarray(times) ** 2, 1)
    lo, hi = -1.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if slope * mid + intercept < 0:
            lo = mid
        else:
            hi = mid
    k = 1 / cos(asin(spacing_cm / 2 / radius_cm))
    return float((lo + hi) / 2 / k)


PARAMS = {"angles_deg": SOURCE_ANGLES, "times": SOURCE_TIMES, "distance_cm": 60.0, "radius_cm": 1.47, "spacing_cm": 2.5}
VARIANTS = [
    {"angles_deg": (2.0, 3.0, 4.0, 5.0, 6.0), "times": (4.40, 3.00, 2.45, 2.12, 1.90), "distance_cm": 60.0, "radius_cm": 1.47, "spacing_cm": 2.5},
    {"angles_deg": (2.0, 3.0, 4.0, 5.0, 6.0), "times": (5.10, 3.30, 2.66, 2.28, 2.03), "distance_cm": 60.0, "radius_cm": 1.5, "spacing_cm": 2.0},
    {"angles_deg": (2.5, 3.5, 4.5, 5.5), "times": (3.60, 2.70, 2.28, 2.00), "distance_cm": 50.0, "radius_cm": 2.0, "spacing_cm": 3.0},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
