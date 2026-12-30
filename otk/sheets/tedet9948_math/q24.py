"""ข้อ 24 — 360 girls; 55% share 5 : 6, so 30% choose homework.

``check`` counts the girls group by group; a is the 252°."""
from fractions import Fraction

PARAMS = {'a': 252}
ANSWER = 108
VARIANTS = [{'a': 240}]


def solve(a=252):
    return Fraction(1200 * (360 - a), 360) * (100 - 40 - 5) / 100 * Fraction(6, 11)


def check(a=252):
    girls = 1200 - 1200 * a // 360
    answers = girls * 40 // 100
    others = answers // 8
    return next(6 * k for k in range(girls) if answers + others + 5 * k + 6 * k == girls)

