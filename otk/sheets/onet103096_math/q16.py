"""ข้อ 16 — The ends −3c and c are roots: their product −3c² = −6c gives c = 2.

``check`` tries values of c and tests both ends."""
from fractions import Fraction

PARAMS = {'k': 6}
ANSWER = 2
VARIANTS = [{'k': 3}, {'k': 9}, {'k': 12}]


def solve(k=6):
    return Fraction(k, 3)


def check(k=6):
    for n in range(1, 200):
        c = Fraction(n, 6)
        if all(x * x + 2 * c * x - k * c == 0 for x in (-3 * c, c)):
            return c
