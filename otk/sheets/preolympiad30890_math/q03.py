"""ข้อ 3 — 1.5 + 3.8 = 5.3, which is 0.7 less than 6.

1 1/2 and 3 a/5 against ``target``. ``check`` counts tenths."""
from fractions import Fraction

PARAMS = {'a': 4, 'target': 6}
ANSWER = Fraction(7, 10)
VARIANTS = [{'a': 1}, {'target': 8}, {'a': 2, 'target': 5}]


def solve(a=4, target=6):
    return target - (Fraction(3, 2) + 3 + Fraction(a, 5))


def check(a=4, target=6):
    return (10 * target - 15 - (30 + 2 * a)) / 10
