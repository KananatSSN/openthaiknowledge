"""ข้อ 1 — 6.8, 7.9, 8.2 and 6.4.

``check`` works in tenths; a is the number of tenths in the fourth number."""
from fractions import Fraction

PARAMS = {'a': 34}
ANSWER = 146
VARIANTS = [{'a': 32}]


def solve(a=34):
    x = [4 + Fraction(28, 10), 7 + Fraction(9, 10), 5 + Fraction(32, 10), 3 + Fraction(a, 10)]
    return 10 * (max(x) + min(x))


def check(a=34):
    x = sorted((40 + 28, 70 + 9, 50 + 32, 30 + a))
    return x[0] + x[-1]

