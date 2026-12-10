"""ข้อ 1.5 — P(1) = 0 gives m − n = 10 and P(−1) = 0 gives m + n = 0: m = 5, n = −5 and 2m − 3n = 25.

The answer is 2m − 3n. ``check`` solves with numpy."""

from fractions import Fraction

PARAMS = {'c': 6, 'd': -5}
ANSWER = 25
VARIANTS = [{'c': 4}, {'d': -7}, {'c': 2, 'd': -3}]


def solve(c=6, d=-5):
    # 1 + m − (n + c) + d = 0 ; −1 + m + (n + c) + d = 0
    m = Fraction(-d, 1)
    n = m + 1 - c + d
    v = 2 * m - 3 * n
    return int(v) if v.denominator == 1 else float(v)


def check(c=6, d=-5):
    import numpy as np
    m, n = np.linalg.solve([[1, -1], [1, 1]], [-1 + c - d, 1 - c - d])
    v = 2 * m - 3 * n
    return int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
