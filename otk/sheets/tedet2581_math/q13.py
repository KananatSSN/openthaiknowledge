"""ข้อ 13 — r(12 − 2r)/2 is largest for r = 3.

``check`` scans the radii; w is the 12."""
from fractions import Fraction

PARAMS = {'w': 12}
ANSWER = 9
VARIANTS = [{'w': 20}]


def solve(w=12):
    return Fraction(w * w, 16)


def check(w=12):
    return max(Fraction(r, 10) * (w - Fraction(r, 5)) / 2 for r in range(1, 5 * w))

