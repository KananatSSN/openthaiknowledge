"""ข้อ 38 — the cylinder holds π·12²·3 = 432π and each ball (4/3)π, so 324 balls (option 1).

The answer is the count for cylinder height h and radius R and ball radius r. ``check`` compares volumes in floats."""

from fractions import Fraction

PARAMS = {'h': 3, 'R': 12, 'r': 1}
ANSWER = 324
VARIANTS = [{'h': 4}, {'R': 6}, {'h': 8, 'R': 3, 'r': 1}]
TOL = 1e-9


def solve(h=3, R=12, r=1):
    v = Fraction(R * R * h) / (Fraction(4, 3) * r ** 3)
    return int(v) if v.denominator == 1 else float(v)


def check(h=3, R=12, r=1):
    import math
    cyl = math.pi * R * R * h
    ball = 4 / 3 * math.pi * r ** 3
    v = cyl / ball
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
