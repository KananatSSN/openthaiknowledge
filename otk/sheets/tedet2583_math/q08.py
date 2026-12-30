"""ข้อ 8 — C has 20, and (40 − 3x)/2 = (60 + 3x)/6 gives x = 5.

``check`` tries the steps; t is the 100."""
from fractions import Fraction

PARAMS = {'t': 100}
ANSWER = 25
VARIANTS = [{'t': 160}]


def solve(t=100):
    return Fraction(t, 5) + Fraction(t, 20)


def check(t=100):
    for i in range(1, 400):
        x = Fraction(i, 4)
        g = [Fraction(t, 5) + k * x for k in (-2, -1, 0, 1, 2)]
        if (g[0] + g[1]) / 2 * 2 == (g[2] + g[3] + g[4]) / 3:
            return g[3]
    return None

