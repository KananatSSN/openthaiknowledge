"""ข้อ 27 — Circle n has the radius n + 1; the centres are between 14 and 30 cm below A.

``check`` tests the distances; m is the circle 14."""
from fractions import Fraction

PARAMS = {'m': 14}
ANSWER = 15
VARIANTS = [{'m': 12}]


def solve(m=14):
    # 14 < n + 1 < 2(m + 1)
    return 2 * (m + 1) - 14 - 1


def check(m=14):
    radius = lambda n: Fraction(4 + 2 * (n - 1), 2)
    n = 0
    for k in range(1, 100):
        centre = radius(k)
        n += abs(centre - radius(6)) > radius(6) and abs(centre - radius(m)) < radius(m)
    return n

