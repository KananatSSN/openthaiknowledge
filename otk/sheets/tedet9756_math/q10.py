"""ข้อ 10 — 5x² = 225, and the area is x².

``check`` takes the lengths; c is the hypotenuse 15."""
from fractions import Fraction
from math import hypot

PARAMS = {'c': 15}
ANSWER = 45
VARIANTS = [{'c': 20}]


def solve(c=15):
    return Fraction(c * c, 5)


def check(c=15):
    low, high = 0.0, float(c)
    for _ in range(200):
        x = (low + high) / 2
        if hypot(x, 2 * x) < c:
            low = x
        else:
            high = x
    return round(low * 2 * low / 2, 6)

