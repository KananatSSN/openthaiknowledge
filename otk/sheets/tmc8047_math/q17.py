"""ข้อ 17 — The part of the quarter circle above MN is 8π/3 − 2√3, so B = 8 + 2√3 − 8π/3 and the sum is 2 + 3 + 8/3 + 8 = 47/3.

``check`` measures the area with thin strips and compares; side is the 4."""
from fractions import Fraction
from math import pi, sqrt

PARAMS = {'side': 4}
ANSWER = Fraction(47, 3)
VARIANTS = [{'side': 8}]


def solve(side=4):
    # B = side²/2 + (side²/8)√3 − (side²/6)π
    s2 = side * side
    return Fraction(s2, 2) + Fraction(s2, 8) + 3 + Fraction(s2, 6)


def check(side=4):
    n, area = 200000, 0.0
    h = side / 2 / n
    for i in range(n):
        y = side / 2 + (i + 0.5) * h
        area += (side - sqrt(side * side - y * y)) * h
    for r6 in range(1, 120):
        for p in range(1, 12):
            s = area + r6 * pi / 6 - p * sqrt(3)
            if abs(s - round(s)) < 1e-6 and round(s) == side * side // 2:
                return round(s) + p + 3 + Fraction(r6, 6)

