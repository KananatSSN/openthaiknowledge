"""ข้อ 8 — OH = √(25 − 24) = 1.

``check`` uses the chord theorem AH · HB = HP · (10 − HP); s is the 24 = (2√6)²."""
from math import sqrt

PARAMS = {'s': 24}
ANSWER = 4
VARIANTS = [{'s': 16}]


def solve(s=24):
    return 5 - sqrt(25 - s)


def check(s=24):
    return min(h / 10 for h in range(1, 100) if abs(h / 10 * (10 - h / 10) - s) < 1e-9)

