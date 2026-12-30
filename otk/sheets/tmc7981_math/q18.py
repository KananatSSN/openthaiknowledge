"""ข้อ 18 — The focal lengths are the distances 2c: x²/100 + 7y²/75 = 1 and x²/4 − y²/3 = 1 meet at (±4, ±3): area 48.

``check`` finds y by bisection on the ellipse; h is the squared half focal distance 7 of the hyperbola."""
from math import sqrt

PARAMS = {'h': 7}
ANSWER = 48
VARIANTS = [{'h': 9}]


def solve(h=7):
    b2, k2 = 100 - 625 * 7 / 49, h - 4
    y2 = (1 - 4 / 100) / (4 / (100 * k2) + 1 / b2)
    return 4 * sqrt(y2 * 4 * (1 + y2 / k2))


def check(h=7):
    b2 = 100 - (25 / 7 * sqrt(7)) ** 2
    lo, hi = 0.0, sqrt(b2)
    for _ in range(200):
        y = (lo + hi) / 2
        x2 = 100 * (1 - y * y / b2)
        lo, hi = (y, hi) if x2 / 4 - y * y / (h - 4) > 1 else (lo, y)
    return round(4 * lo * sqrt(100 * (1 - lo * lo / b2)), 9)
