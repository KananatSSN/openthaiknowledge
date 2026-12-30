"""ข้อ 15 — 6 by 4 cm.

``check`` tries whole widths; s is the area beside A."""
from fractions import Fraction

PARAMS = {'s': 36}
ANSWER = 24
VARIANTS = [{'s': 45}]


def solve(s=36):
    return Fraction(30, Fraction(15, 3)) * Fraction(s, 9)


def check(s=36):
    return next(w * h for w in range(1, 31) for h in range(1, 31) if 9 * h == s and w * 5 == 30)

