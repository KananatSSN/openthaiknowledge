"""ข้อ 6 — 300 − 105 − 60 − 60 − 11.

``check`` tries the numbers; r is the 11 others."""
from fractions import Fraction

PARAMS = {'r': 11}
ANSWER = 64
VARIANTS = [{'r': 25}]


def solve(r=11):
    music = Fraction(35 * 300, 100)
    return 300 - music - music / Fraction(7, 4) - Fraction(20 * 300, 100) - r


def check(r=11):
    food = next(f for f in range(301) if 7 * f * 100 == 4 * 35 * 300)
    return next(s for s in range(301) if s + food + r + 300 * 55 // 100 == 300)

