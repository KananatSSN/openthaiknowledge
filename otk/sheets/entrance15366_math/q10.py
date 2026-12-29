"""ข้อ 10 — greatest at x = −2 and y = 8: (4 + 1)/10.

``check`` scans both ranges."""
from fractions import Fraction as F

PARAMS = {'x': (-2, 2), 'y': (8, 13)}
ANSWER = 0.5
VARIANTS = [{'x': (-3, 2), 'y': (7, 13)}, {'y': (3, 13)}]


def solve(x=(-2, 2), y=(8, 13)):
    return F(2 ** -x[0] + 1, y[0] + 2)


def check(x=(-2, 2), y=(8, 13)):
    return max((0.5 ** (i / 4) + 1) / (j / 4 + 2) for i in range(4 * x[0], 4 * x[1] + 1) for j in range(4 * y[0], 4 * y[1] + 1))
