"""ข้อ 2 — 3 · 3⁶ = 3⁷ and 36⁹/72⁶ = 3⁶.

``check`` computes the numbers and divides by 3; n is the exponent 3 of 9³."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 13
VARIANTS = [{'n': 5}]


def solve(n=3):
    return 1 + 2 * n + 18 - 12


def check(n=3):
    count = 0
    for x in (3 * 9 ** n, Fraction(36 ** 9, 72 ** 6)):
        while x > 1:
            x = Fraction(x) / 3
            count += 1
    return count if x == 1 else None

