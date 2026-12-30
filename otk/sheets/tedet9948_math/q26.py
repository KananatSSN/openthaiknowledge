"""ข้อ 26 — Half of 28 is 8t/2, so P = (8, 7/2) and the slope is 7/16.

``check`` halves the area for slopes one by one; c is the x-coordinate 2 of C."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = 112
VARIANTS = [{'c': 4}]


def solve(c=2):
    t = Fraction((8 + 8 - c) * 4, 2) / 8
    m = t / 8
    return m.numerator * m.denominator


def check(c=2):
    for b in range(1, 100):
        for a in range(1, b):
            x = Fraction(a, b)
            p = ((0, 0), (8, 8 * x), (8, 4), (c, 4))
            upper = sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(p, p[1:] + p[:1])) / 2
            if upper == 8 * 8 * x / 2:
                return a * b
    return None

