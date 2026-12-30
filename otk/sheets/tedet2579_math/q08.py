"""ข้อ 8 — 14/9 − 3/2 = 1/18, so a = 18 · 1/3.

``check`` computes with long decimals; d is the repeated digit of 0.333…."""
from fractions import Fraction

PARAMS = {'d': 3}
ANSWER = 6
VARIANTS = [{'d': 2}]


def solve(d=3):
    return 18 * Fraction(d, 9)


def check(d=3):
    diff = float('0.' + str(d) * 17)
    return round(diff / (float('1.' + '5' * 17) - 1.5), 6)

