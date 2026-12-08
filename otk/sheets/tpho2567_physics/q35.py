"""Experiment 1: epsilon1 จากความชันกราฟ a กับ sin(theta) ของลูกเหล็ก."""

from ._rolling import GRAVITY, accelerations, fit, sines

SOURCE_ANGLES = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0)
SOURCE_TIMES = (5.07, 3.75, 3.10, 2.75, 2.40, 2.21, 2.04, 1.93, 1.84, 1.74)


def solve(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, gravity=GRAVITY):
    slope, _ = fit(sines(angles_deg), accelerations(times, distance_cm))
    return gravity / slope - 1


def check(angles_deg=SOURCE_ANGLES, times=SOURCE_TIMES, distance_cm=60.0, gravity=GRAVITY):
    import numpy as np

    x = np.sin(np.radians(angles_deg))
    y = 2 * distance_cm / 100 / np.asarray(times) ** 2
    slope = np.linalg.lstsq(np.column_stack([x, np.ones(len(x))]), y, rcond=None)[0][0]
    return float(gravity / slope - 1)


PARAMS = {"angles_deg": SOURCE_ANGLES, "times": SOURCE_TIMES, "distance_cm": 60.0, "gravity": GRAVITY}
VARIANTS = [
    {"angles_deg": (1.0, 2.0, 3.0, 4.0, 5.0), "times": (3.80, 2.70, 2.20, 1.92, 1.70), "distance_cm": 60.0, "gravity": GRAVITY},
    {"angles_deg": (1.0, 2.0, 3.0, 4.0, 5.0), "times": (3.40, 2.42, 1.98, 1.72, 1.54), "distance_cm": 50.0, "gravity": GRAVITY},
    {"angles_deg": (2.0, 3.0, 4.0, 5.0, 6.0), "times": (2.60, 2.12, 1.84, 1.65, 1.51), "distance_cm": 60.0, "gravity": GRAVITY},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
