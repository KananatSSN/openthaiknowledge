"""ข้อ 18 — The water rises 40 cm in 30 minutes.

``check`` fills minute by minute; m is the 42 minutes past 15."""
from fractions import Fraction

PARAMS = {'m': 42}
ANSWER = 106
VARIANTS = [{'m': 33}]


def solve(m=42):
    return 70 + Fraction(40, 30) * (m - 15)


def check(m=42):
    level = Fraction(30)
    for _ in range(14 * 60 + 45, 15 * 60 + m):
        level += Fraction(70 - 30, 30)
    return level

