"""ข้อ 22 — 4x² + 3ax + 2b has the roots −2 and 1: a = 4/3 and b = −4.

``check`` tries thirds for a and b."""
from fractions import Fraction as F

PARAMS = {'p': -2, 'q': 1}
ANSWER = F(-8, 3)
VARIANTS = [{'p': -1}, {'p': 2, 'q': 3}]


def solve(p=-2, q=1):
    return F(-4 * (p + q), 3) + 2 * p * q


def check(p=-2, q=1):
    def slope(x, a, b):
        return 4 * x ** 3 + 3 * a * x * x + 2 * b * x
    out, = [F(i + j, 3) for i in range(-60, 61) for j in range(-60, 61)
            if slope(p, F(i, 3), F(j, 3)) == 0 == slope(q, F(i, 3), F(j, 3))]
    return out
