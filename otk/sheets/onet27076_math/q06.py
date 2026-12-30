"""ข้อ 6 — 12 months of 40 baht: a = 480b. The answer is the option number.

``check`` adds the months; months is the number of months in one payment."""
from fractions import Fraction

PARAMS = {'months': 12}
ANSWER = 4
VARIANTS = [{'months': 1}]


def solve(months=12):
    return {Fraction(1, 480): 1, Fraction(1, 40): 2, Fraction(40): 3, Fraction(480): 4}[Fraction(40 * months)]


def check(months=12):
    b, a = 960, 0
    for _ in range(months):
        a += 40 * b
    return [b / 480, b / 40, 40 * b, 480 * b].index(a) + 1

