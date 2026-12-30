"""ข้อ 74 — −x ≥ 0 is needed, but 3 − 2x = −x gives 3 and 3 − 2x = x gives 1: no solution.

``check`` scans the line exactly; s is the sign in front of x on the right side."""
from fractions import Fraction

PARAMS = {'s': -1}
ANSWER = 0
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return sum(s * x >= 0 for x in {Fraction(3, 2 + s), Fraction(3, 2 - s)})


def check(s=-1):
    return sum(abs(3 - 2 * Fraction(k, 6)) == s * Fraction(k, 6) for k in range(-600, 601))
