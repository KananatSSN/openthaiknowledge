"""ข้อ 26 — y = a(x + 3)² + 4 through (−1, 0) gives a = −1, and a + b + c = y(1) = −12: the answer is 12.

The answer is |a + b + c|. ``check`` solves for a, b, c with numpy."""

from fractions import Fraction

PARAMS = {'vx': -3, 'vy': 4, 'px': -1, 'py': 0}
ANSWER = 12
VARIANTS = [{'vy': 8}, {'px': 1}, {'vx': 2, 'vy': -3, 'px': 0, 'py': 1}]
TOL = 1e-6


def solve(vx=-3, vy=4, px=-1, py=0):
    a = Fraction(py - vy, (px - vx) ** 2)
    v = abs(a * (1 - vx) ** 2 + vy)
    return int(v) if v.denominator == 1 else float(v)


def check(vx=-3, vy=4, px=-1, py=0):
    import numpy as np
    M = np.array([[vx * vx, vx, 1.0], [2 * vx, 1.0, 0.0], [px * px, px, 1.0]])
    a, b, c = np.linalg.solve(M, np.array([vy, 0.0, py]))
    v = float(abs(a + b + c))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
