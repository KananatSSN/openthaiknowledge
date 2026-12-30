"""ข้อ 4 — 7 and 8.

``check`` works in hundredths; b is the 1.76 in hundredths."""
from fractions import Fraction

PARAMS = {'b': 176}
ANSWER = 15
VARIANTS = [{'b': 184}]


def solve(b=176):
    return sum(d for d in range(10) if Fraction(946 - 482, 100) < 4 + Fraction(10 * d + 3, 100) < Fraction(b + 314, 100))


def check(b=176):
    return sum(x // 10 % 10 for x in range(465, b + 314) if x % 10 == 3 and x < 500)

