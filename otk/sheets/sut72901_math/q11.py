"""ข้อ 11–12 — ทรงกลม x² + y² + z² + Dx + Ey + Fz + G = 0 (D = 2√5, E = 2, F = −4√3, G = 16). ข้อ 11: center (−D/2, −E/2, −F/2)
= (−√5, −1, 2√3). ``check`` finds the point where the gradient of the left side vanishes (numpy linear solve).
"""

import math

import numpy as np

PARAMS = {"D": 2 * math.sqrt(5), "E": 2.0, "F": -4 * math.sqrt(3), "G": 16.0}
ANSWER = (-math.sqrt(5), -1.0, 2 * math.sqrt(3))
VARIANTS = [{"D": 0.0}, {"E": -4.0}, {"F": 2.0, "G": 0.0}]
TOL = 1e-9


def solve(D=2 * math.sqrt(5), E=2.0, F=-4 * math.sqrt(3), G=16.0):
    return (-D / 2, -E / 2, -F / 2)


def check(D=2 * math.sqrt(5), E=2.0, F=-4 * math.sqrt(3), G=16.0):
    return tuple(float(v) for v in np.linalg.solve(2 * np.eye(3), -np.array([D, E, F])))
