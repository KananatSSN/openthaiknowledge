"""ข้อ 11 — One eighth of π(5/4)². The answer is the option number.

``check`` compares with each option; n is the number of sides of the net."""
from fractions import Fraction
from math import pi, sin

PARAMS = {'n': 8}
ANSWER = 5
VARIANTS = [{'n': 4}]


def solve(n=8):
    return {Fraction(25, 64): 4, Fraction(25, 128): 5}.get(Fraction(25, 16) / n)


def check(n=8):
    steps = 1000
    area = 0.0
    for k in range(steps):                       # thin triangles between the two radii
        area += 1.25 * 1.25 * sin(2 * pi / n / steps) / 2
    ok = [k for k, v in enumerate((10, 625 / 64, 625 / 128, 25 / 64, 25 / 128), 1) if abs(v * pi - area) < 1e-4]
    return ok[0] if len(ok) == 1 else None

