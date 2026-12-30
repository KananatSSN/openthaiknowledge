"""ข้อ 17 — The part of the big quarter circle below MN is 2√3 + 4π/3; without the small one, π, A = 2√3 + π/3 and the sum is 2 + 3 + 1/3 = 16/3.

``check`` measures the area with thin strips and compares; side is the 4."""
from fractions import Fraction
from math import pi, sqrt

PARAMS = {'side': 4}
ANSWER = Fraction(16, 3)
VARIANTS = [{'side': 8}]


def solve(side=4):
    # A = (side²/8)√3 + (side²/12 − side²/16)π
    s2 = side * side
    return Fraction(s2, 8) + 3 + Fraction(s2, 48)


def check(side=4):
    n, area = 200000, 0.0
    h = side / 2 / n
    for i in range(n):
        y = (i + 0.5) * h
        area += (sqrt(side * side - y * y) - sqrt(side * side / 4 - y * y)) * h
    for r3 in range(1, 60):
        p = (area - r3 * pi / 3) / sqrt(3)
        if abs(p - round(p)) < 1e-6:
            return round(p) + 3 + Fraction(r3, 3)

