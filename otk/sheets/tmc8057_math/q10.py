"""ข้อ 10 — Subtracting gives 8y² = 0, so y = 0 and x = ±1: two points.

``check`` walks round the circle; k is the 9 and c the right side of the first equation."""
from fractions import Fraction

PARAMS = {'k': 9, 'c': 1}
ANSWER = 2
VARIANTS = [{'c': 4}]


def solve(k=9, c=1):
    # x² + ky² = c: (k − 1)y² = c − 1
    y2 = Fraction(c - 1, k - 1)
    return 0 if y2 > 1 or y2 < 0 else 2 if y2 in (0, 1) else 4


def check(k=9, c=1):
    # points of the unit circle by the rational parametrisation, sign changes and zeros of x² + ky² − c
    v = [(1 - Fraction(j, 60) ** 2) ** 2 + 4 * k * Fraction(j, 60) ** 2 - c * (1 + Fraction(j, 60) ** 2) ** 2 for j in range(-600, 601)]
    end = 1 - c                                         # the point (−1, 0) at infinity
    return sum(x == 0 for x in v) + (end == 0) + sum(a * b < 0 for a, b in zip(v, v[1:]))
