"""ข้อ 34 — The sides are 3k, 4k, 5k and 6k² = 54, so k = 3 and the perimeter is 36.

``check`` bisects the hypotenuse."""
from math import sqrt

PARAMS = {'area': 54}
ANSWER = 36
VARIANTS = [{'area': 96}]


def solve(area=54):
    return 12 * sqrt(area / 6)


def check(area=54):
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if (0.6 * c) * (0.8 * c) / 2 < area else (lo, c)
    return lo * 2.4
