"""ข้อ 2.4 — axis x = −2 gives b = 4a; the two points give b = −8, so a = −2 and c = 2: a² + b² + c² = 72.

The answer is a² + b² + c². ``check`` solves the system with numpy."""

from fractions import Fraction

PARAMS = {'axis': -2, 'p1': (-1, 8), 'p2': (1, -8)}
ANSWER = 72
VARIANTS = [{'p2': (1, -4)}, {'axis': -1}, {'p1': (-1, 6), 'p2': (1, -6)}]


def solve(axis=-2, p1=(-1, 8), p2=(1, -8)):
    import numpy as np
    A = [[p1[0] ** 2, p1[0], 1], [p2[0] ** 2, p2[0], 1], [2 * axis, 1, 0]]
    a, b, c = (Fraction(x).limit_denominator(1000) for x in np.linalg.solve(A, [p1[1], p2[1], 0]))
    v = a * a + b * b + c * c
    return int(v) if v.denominator == 1 else float(v)


def check(axis=-2, p1=(-1, 8), p2=(1, -8)):
    b = Fraction(p1[1] - p2[1], p1[0] - p2[0]) if p1[0] ** 2 == p2[0] ** 2 else None
    a = b / (-2 * axis)
    c = p1[1] - a * p1[0] ** 2 - b * p1[0]
    v = a * a + b * b + c * c
    return int(v) if v.denominator == 1 else float(v)
