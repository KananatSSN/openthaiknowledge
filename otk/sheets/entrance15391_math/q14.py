"""ข้อ 14 — The chord makes an equilateral triangle: sector π/6 less √3/4.

``check`` adds thin strips across the segment."""
from math import asin, cos, pi, sin, sqrt

PARAMS = {'chord': 1}
ANSWER = pi / 6 - sqrt(3) / 4
VARIANTS = [{'chord': 1.5}, {'chord': 0.8}]


def solve(chord=1):
    t = 2 * asin(chord / 2)
    return (t - sin(t)) / 2


def check(chord=1):
    n, half = 2000, asin(chord / 2)
    h = half / n                                # strips of height 2 sin u and width sin u du
    return sum(2 * sin(u) ** 2 for u in ((k + 0.5) * h for k in range(n))) * h if cos(half) > 0 else None


TOL = 1e-6
