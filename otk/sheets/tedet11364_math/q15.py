"""ข้อ 15 — 3/5 of 315 + 375.

``check`` tries the prices; s is the 400 baht."""
from fractions import Fraction

PARAMS = {'s': 400}
ANSWER = 414
VARIANTS = [{'s': 300}]


def solve(s=400):
    return Fraction(3, 5) * (350 * Fraction(90, 100) + s * Fraction(85, 100) + 35)


def check(s=400):
    total = 350 - 35 + s - Fraction(15 * s, 100) + 35
    return next(x for x in range(1, 2000) if 2 * x == 3 * (total - x))

