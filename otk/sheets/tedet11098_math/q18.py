"""ข้อ 18 — 18h + 54 = 250 gives the volume 27h = 294.

``check`` halves an interval for the height; h is the 10 cm."""
from fractions import Fraction

PARAMS = {'h': 10}
ANSWER = 44
VARIANTS = [{'h': 13}]


def solve(h=10):
    x = Fraction(50 + 20 * h - 54, 18)
    return 27 * x - 25 * h


def check(h=10):
    low, high = 0.0, 1000.0
    for _ in range(200):
        x = (low + high) / 2
        if 2 * 3 * 9 + 2 * 3 * 3 * x < 2 * 25 + 4 * 5 * h:
            low = x
        else:
            high = x
    return round(3 * 9 * low - 25 * h, 6)

