"""ข้อ 3 — A = (3 − 5)/3 = −2/3, then B = −A = 2/3 and C = A + 5 = 13/3: B − A + 2C = 10.

The answer is B − A + 2C. ``check`` solves a linear system from three sample points with numpy."""

from fractions import Fraction

PARAMS = {'p': 3, 'q': -5}
ANSWER = 10
VARIANTS = [{'q': 4}, {'p': 1}, {'p': 6, 'q': 3}]
TOL = 1e-6


def solve(p=3, q=-5):
    A = Fraction(p + q, 3)
    B = -A
    C = A - q
    v = B - A + 2 * C
    return int(v) if v.denominator == 1 else float(v)


def check(p=3, q=-5):
    import numpy as np
    xs = [2.0, 3.0, -1.0]
    M = [[1 / (x - 1), x / (x * x + x + 1), 1 / (x * x + x + 1)] for x in xs]
    r = [(p * x + q) / (x ** 3 - 1) for x in xs]
    A, B, C = np.linalg.solve(np.array(M), np.array(r))
    v = float(B - A + 2 * C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
