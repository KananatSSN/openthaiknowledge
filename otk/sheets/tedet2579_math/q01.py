"""ข้อ 1 — x + (180 − 3x) = 88.

``check`` draws the lines and measures the angle at B; b is the 88."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'b': 88}
ANSWER = 46
VARIANTS = [{'b': 80}]


def solve(b=88):
    return Fraction(180 - b, 2)


def check(b=88):
    for i in range(1, 360):
        x = i / 2
        if 3 * x < 180:
            A, C = rect(1, radians(x)), rect(1, -radians(180 - 3 * x))   # seen from B
            if abs(degrees(phase(A / C)) - b) < 1e-6:
                return x
    return None

