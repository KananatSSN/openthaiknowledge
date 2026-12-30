"""ข้อ 22 — The middle lines are 6 m apart: 2π · 6.

``check`` computes the lengths of the lanes; n is the 7 lanes."""
from math import pi

PARAMS = {'n': 7}
ANSWER = 12
VARIANTS = [{'n': 9}]


def solve(n=7):
    return 2 * (n - 1)


def check(n=7):
    def lane(k):
        r = 36.5 + k - 0.5
        return 2 * 84.39 + 2 * pi * r
    return round((lane(n) - lane(1)) / pi, 6)

