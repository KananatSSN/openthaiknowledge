"""ข้อ 22 — sin(5π/12) = cos(π/12), so it is sin⁻¹ 0 = 0.

``check`` works the value out directly."""
from math import asin, cos, pi, sin

PARAMS = {'m': 5}                               # sin²(mπ/12)
ANSWER = 0
VARIANTS = [{'m': 1}]


def solve(m=5):
    return round(asin(cos((1 + m) * pi / 12) * cos((1 - m) * pi / 12)), 12)


def check(m=5):
    return round(asin(cos(pi / 12) ** 2 - sin(m * pi / 12) ** 2), 12)
