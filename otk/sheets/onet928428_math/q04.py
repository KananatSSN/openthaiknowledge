"""ข้อ 4 — 5/7 − 5/12 = 25/84 = 5/7 · 5/12, and 343 = 7 · 48 + 7: both are right.

``check`` uses exact fractions; d is the 12 in the first statement."""
from fractions import Fraction

PARAMS = {'d': 12}
ANSWER = 1
VARIANTS = [{'d': 11}]


def letter(a, b):
    return 1 + 2 * (not a) + (not b)


def solve(d=12):
    # 5/7 − 5/d = 5(d − 7)/(7d) equals 25/(7d) when d − 7 = 5
    return letter(d == 12, divmod(343, 48) == (7, 7))


def check(d=12):
    return letter(Fraction(5, 7) - Fraction(5, d) == Fraction(5, 7) * Fraction(5, d), Fraction(7 ** 3, 48) == 7 + Fraction(7, 48))

