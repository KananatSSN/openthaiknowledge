"""ข้อ 22 — The line is parallel to OA: a = 1/2 and b · 6/2 = 60.

``check`` takes the area for points of the line; s is the area 60."""
from fractions import Fraction

PARAMS = {'s': 60}
ANSWER = 10
VARIANTS = [{'s': 90}]


def solve(s=60):
    return Fraction(3, 6) * Fraction(2 * s, 6)


def check(s=60):
    for b in range(1, 200):
        for k in range(-20, 21):
            a = Fraction(k, 4)
            if all(abs(6 * (a * x + b) - 3 * x) == 2 * s for x in range(-9, 10)):
                return a * b
    return None

