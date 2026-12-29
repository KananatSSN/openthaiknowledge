"""ข้อ 3 — x²/9 − y²/16 = 1 has foci (±5, 0); the triangle has base 10 and height 3.

``check`` finds the focus by the difference of distances."""
from math import hypot, sqrt

PARAMS = {'a': 3, 'b': 4, 'h': 3}
ANSWER = 15
VARIANTS = [{'h': 7}, {'a': 5, 'b': 12}]


def solve(a=3, b=4, h=3):
    return sqrt(a * a + b * b) * h


def check(a=3, b=4, h=3):
    x, y = a * sqrt(2), b                       # a point of the curve
    lo, hi = float(a), 100.0
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if hypot(x + c, y) - hypot(x - c, y) < 2 * a else (lo, c)
    return round(abs((lo + 2) * (0 - h) - (-lo + 2) * (0 - h)) / 2, 9)
