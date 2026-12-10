"""Experiment 3: C จากความชันกราฟ x_cm กับ 1/tan(theta) หารด้วย R."""

from math import radians, tan

from ._rolling import fit

SOURCE_ANGLES = (1.2, 2.0, 3.1, 4.5, 5.0)
SOURCE_LOW = (37.5, 24.5, 16.2, 11.0, 10.3)
SOURCE_HIGH = (44.5, 26.5, 16.5, 11.4, 10.5)


def solve(angles_deg=SOURCE_ANGLES, low_cm=SOURCE_LOW, high_cm=SOURCE_HIGH, radius_cm=1.25):
    x = [1 / tan(radians(a)) for a in angles_deg]
    y = [(lo + hi) / 2 for lo, hi in zip(low_cm, high_cm)]
    return fit(x, y)[0] / radius_cm


def check(angles_deg=SOURCE_ANGLES, low_cm=SOURCE_LOW, high_cm=SOURCE_HIGH, radius_cm=1.25):
    import numpy as np

    x = 1 / np.tan(np.radians(angles_deg))
    y = (np.asarray(low_cm) + np.asarray(high_cm)) / 2
    return float(np.polyfit(x, y, 1)[0] / radius_cm)


PARAMS = {"angles_deg": SOURCE_ANGLES, "low_cm": SOURCE_LOW, "high_cm": SOURCE_HIGH, "radius_cm": 1.25}
VARIANTS = [
    {"angles_deg": (1.0, 2.0, 3.0, 4.0, 5.0), "low_cm": (48.0, 24.5, 16.0, 12.0, 9.6), "high_cm": (52.0, 26.0, 17.0, 12.6, 10.2), "radius_cm": 1.25},
    {"angles_deg": (1.5, 2.5, 3.5, 4.5), "low_cm": (37.0, 22.5, 16.0, 12.5), "high_cm": (40.0, 24.0, 17.0, 13.1), "radius_cm": 1.5},
    {"angles_deg": (2.0, 3.0, 4.0, 5.0), "low_cm": (19.0, 12.8, 9.6, 7.6), "high_cm": (21.0, 13.6, 10.2, 8.2), "radius_cm": 1.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
