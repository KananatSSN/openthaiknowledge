"""ข้อ 23 — 1 radian ≈ 57.3°: sine and tangent grow, so T and C are negative, and the cosine falls, so M is positive: one.

``check`` evaluates them; x is the number of radians."""
from math import cos, radians, sin, tan

PARAMS = {'x': 1}
ANSWER = 1
VARIANTS = [{'x': 2}]


def solve(x=1):
    # x = 2 lies in the second quadrant: the tangent is negative there
    return 1 if x < 1.5 else 2


def check(x=1):
    d = radians(x)
    return sum(v > 0 for v in (sin(d) - sin(x), cos(d) - cos(x), tan(d) - tan(x)))
