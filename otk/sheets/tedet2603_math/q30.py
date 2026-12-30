"""ข้อ 30 — DN is half of AB: 12.

``check`` measures triangles with ∠B = 2∠C with coordinates; c is the 24."""
from fractions import Fraction
from math import cos, radians, sin, tan

PARAMS = {'c': 24}
ANSWER = 12
VARIANTS = [{'c': 30}]


def solve(c=24):
    return Fraction(c, 2)


def check(c=24):
    out = set()
    for g in (25, 32, 40):                   # the angle C
        x, y = c * cos(radians(2 * g)), c * sin(radians(2 * g))
        a = x + y / tan(radians(g))
        out.add(round(a / 2 - x, 6))
    return out.pop() if len(out) == 1 else None
