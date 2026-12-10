"""Experiment 2: epsilon2 จากความชันกราฟ a กับ theta (rad) ของลูกยาง."""

from math import radians

from ._rolling import GRAVITY, accelerations, fit

SOURCE_ANGLES = (2.0, 2.4, 2.7, 3.2, 3.5, 3.9, 4.2, 4.6, 5.0, 5.4)
SOURCE_TIMES = (4.53, 3.72, 3.35, 2.96, 2.77, 2.56, 2.46, 2.30, 2.18, 2.11)


def solve(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, gravity=GRAVITY):
    slope, _ = fit([radians(a) for a in angles_deg], accelerations(times, distance_cm))
    return gravity / slope - 1


def check(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, gravity=GRAVITY):
    import numpy as np

    x = np.radians(angles_deg)
    y = 2 * distance_cm / 100 / np.asarray(times) ** 2
    slope = np.polyfit(x, y, 1)[0]
    return float(gravity / slope - 1)


PARAMS = {"angles_deg": SOURCE_ANGLES, "times": SOURCE_TIMES, "distance_cm": 60.0, "gravity": GRAVITY}
VARIANTS = [
    {"angles_deg": (2.0, 3.0, 4.0, 5.0, 6.0), "times": (4.40, 3.00, 2.45, 2.12, 1.90), "distance_cm": 60.0, "gravity": GRAVITY},
    {"angles_deg": (2.0, 3.0, 4.0, 5.0, 6.0), "times": (5.10, 3.30, 2.66, 2.28, 2.03), "distance_cm": 60.0, "gravity": GRAVITY},
    {"angles_deg": (2.5, 3.5, 4.5, 5.5), "times": (3.60, 2.70, 2.28, 2.00), "distance_cm": 50.0, "gravity": GRAVITY},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
