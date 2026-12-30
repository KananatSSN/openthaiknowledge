"""ข้อ 16 — The legs are 2.5 cm, so 14 + 12h = 86.

``check`` tries heights and adds the six faces; s is the area 86."""
from fractions import Fraction
from math import hypot

PARAMS = {'s': 86}
ANSWER = 6
VARIANTS = [{'s': 122}]


def solve(s=86):
    return Fraction(s - 14, 12)


def check(s=86):
    leg = hypot((5 - 2) / 2, 2)
    return next(h for h in range(1, 100) if abs(2 * (2 + 5) * 2 / 2 + (2 + 5 + 2 * leg) * h - s) < 1e-9)

