"""ข้อ 46 — a = 93 and c = 93/62 = 1.5, so the nearest distance is 91.5.

``check`` measures from the focus to points of the ellipse."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'den': 62}
ANSWER = 91.5
VARIANTS = [{'den': 31}]


def solve(den=62):
    return 93 - 93 / den


def check(den=62):
    c = 93 / den
    b = sqrt(93 ** 2 - c * c)
    return min(hypot(93 * cos(t) - c, b * sin(t)) for t in (k * pi / 180 for k in range(360)))
