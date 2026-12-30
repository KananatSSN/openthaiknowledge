"""ข้อ 9 — k = 8 and x = (5 ± √19)/2.

``check`` computes the roots; c is the 3."""
from math import sqrt

PARAMS = {'c': 3}
ANSWER = 14
VARIANTS = [{'c': 5}]


def solve(c=3):
    return 25 - 2 * c - 5


def check(c=3):
    k = next(k for k in range(1, 100) if 64 == 8 * k)
    r1, r2 = ((10 + s * sqrt(100 - 4 * (k - 6) * c)) / (2 * (k - 6)) for s in (1, -1))
    A, B = r1 + r2, (r1 - r2) ** 2
    return round(B - A, 9)

