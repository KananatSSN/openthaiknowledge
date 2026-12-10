"""ข้อ 15 — x(t) ของระบบ x′ + x − y′ + y = 0, x′ + y′ + 2y = 0, x(0) = 0, y(0) = 1: x = −√3 e^{−t/2} sin(√3t/2)
(the system of buu73254 q17; the paper asks for x only).

The answer is ((λ, ω), x's (cos, sin) coefficients) = ((−1/2, √3/2), (0, −√3)).
"""

import math

from otk.sheets.buu73254_math import q17

PARAMS = {"x0": 0.0, "y0": 1.0}
ANSWER = ((-0.5, math.sqrt(3) / 2), (0.0, -math.sqrt(3)))
VARIANTS = [{"x0": 1.0}, {"y0": 0.0, "x0": 2.0}, {"x0": -1.0, "y0": 2.0}]
TOL = 1e-6


def solve(x0=0.0, y0=1.0):
    return q17.solve(x0, y0)[:2]


def check(x0=0.0, y0=1.0):
    return q17.check(x0, y0)[:2]
