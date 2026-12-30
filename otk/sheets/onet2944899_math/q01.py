"""ข้อ 1 — x = 3 and y = −4, so the sum is −1.

``check`` counts the factors 3 and the decimal places; a is the 27."""
from fractions import Fraction
from math import log

PARAMS = {'a': 27}
ANSWER = -1
VARIANTS = [{'a': 243}]


def solve(a=27):
    return round(log(a, 3)) - 4


def check(a=27):
    x = 0
    while 3 ** x < a:
        x += 1
    return x + next(y for y in range(0, -10, -1) if Fraction(25, 100000) == Fraction(5, 2) * Fraction(10) ** y)

