"""ข้อ 11 — 2x + y = 22 and 2y + z = 22 with 2x + y + z = 24 give z = 2, y = 10 and x = 6.

The answer is x. ``check`` solves the equations with numpy."""

from fractions import Fraction

PARAMS = {'tri': 22, 'quad': 24}
ANSWER = 6
VARIANTS = [{'quad': 26}, {'tri': 26, 'quad': 28}, {'tri': 30, 'quad': 34}]


def solve(tri=22, quad=24):
    z = quad - tri
    y = Fraction(tri - z, 2)
    x = (tri - y) / 2
    return int(x) if x.denominator == 1 else float(x)


def check(tri=22, quad=24):
    import numpy as np
    x, y, z = np.linalg.solve([[2, 1, 0], [0, 2, 1], [2, 1, 1]], [tri, tri, quad])
    return int(round(x)) if abs(x - round(x)) < 1e-9 else float(x)
