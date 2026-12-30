"""ข้อ 6 — 135° − 108°.

``check`` measures the angle with coordinates; n is the number of sides 8."""
from fractions import Fraction
from cmath import phase, pi, rect
from math import degrees

PARAMS = {'n': 8}
ANSWER = 27
TOL = 1e-06
VARIANTS = [{'n': 10}]


def solve(n=8):
    inner = lambda k: 180 - Fraction(360, k)
    return inner(n) - inner(5)


def check(n=8):
    # both polygons stand on the side from 0 to 1; the next sides start at 1
    a, b = rect(1, 2 * pi / n), rect(1, 2 * pi / 5)
    return round(degrees(phase(b / a)), 6)

