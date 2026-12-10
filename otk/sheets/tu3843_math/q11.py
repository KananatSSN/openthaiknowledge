"""ข้อ 11 — the denominator is (x + 3)(x − 5)(x − 2): A = 160/40 = 4, −B = 48/24 so B = −2, C = −105/−15 = 7; 6A + 2B + C = 27.

The answer is 6A + 2B + C. ``check`` solves from three sample points with numpy."""

from fractions import Fraction

PARAMS = {'num': (13, -40, -77), 'w': (6, 2, 1)}
ANSWER = 27
VARIANTS = [{'w': (1, 1, 1)}, {'num': (1, 0, 0)}, {'num': (13, -40, -70)}]
TOL = 1e-6


def solve(num=(13, -40, -77), w=(6, 2, 1)):
    N = lambda x: num[0] * x * x + num[1] * x + num[2]
    A = Fraction(N(-3), (-3 - 5) * (-3 - 2))
    B = -Fraction(N(5), (5 + 3) * (5 - 2))
    C = Fraction(N(2), (2 + 3) * (2 - 5))
    v = w[0] * A + w[1] * B + w[2] * C
    return int(v) if v.denominator == 1 else float(v)


def check(num=(13, -40, -77), w=(6, 2, 1)):
    import numpy as np
    xs = [0.0, 1.0, 3.0]
    M = [[1 / (x + 3), -1 / (x - 5), 1 / (x - 2)] for x in xs]
    r = [(num[0] * x * x + num[1] * x + num[2]) / (x ** 3 - 4 * x * x - 11 * x + 30) for x in xs]
    A, B, C = np.linalg.solve(np.array(M), np.array(r))
    v = float(w[0] * A + w[1] * B + w[2] * C)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
