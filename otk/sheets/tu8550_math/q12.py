"""ข้อ 12 — the denominator is (x − 4)(x + 3)²: x = 4 gives A = 98/49 = 2, x = −3 gives C = 3, and the x² terms give B = A − 1 = 1:
A + B + C = 6.

The answer is A + B + C. ``check`` solves a linear system from three sample points."""

from fractions import Fraction

PARAMS = {'num': (1, 16, 18), 'r': (4, -3)}
ANSWER = 6
VARIANTS = [{'num': (2, 16, 18)}, {'num': (1, 0, 0)}, {'r': (2, -1)}]
TOL = 1e-6


def solve(num=(1, 16, 18), r=(4, -3)):
    p, q = r
    N = lambda x: num[0] * x * x + num[1] * x + num[2]
    A = Fraction(N(p), (p - q) ** 2)
    C = Fraction(N(q), q - p)
    B = A - num[0]
    v = A + B + C
    return int(v) if v.denominator == 1 else float(v)


def check(num=(1, 16, 18), r=(4, -3)):
    import numpy as np
    p, q = r
    xs = [p + 1.5, q + 0.5, 10.0]
    M = [[1 / (x - p), -1 / (x - q), 1 / (x - q) ** 2] for x in xs]
    rhs = [(num[0] * x * x + num[1] * x + num[2]) / ((x - p) * (x - q) ** 2) for x in xs]
    A, B, C = np.linalg.solve(np.array(M), np.array(rhs))
    v = float(A + B + C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
