"""ข้อ 3 — 4⁵/2² = 256 and 9 ÷ 1/9 = 81: 256 − 81 = 175.

``check`` uses exact fractions; b is the −3."""
from fractions import Fraction

PARAMS = {'b': -3}
ANSWER = 175
VARIANTS = [{'b': -2}]


def solve(b=-3):
    return 2 ** 8 - b * b * 9


def check(b=-3):
    return int(Fraction(4 ** 5, 2 ** 2) - Fraction(b * b) / Fraction(1, 9))

