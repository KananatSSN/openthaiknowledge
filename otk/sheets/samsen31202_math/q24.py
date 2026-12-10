"""ข้อ 24 — 1080 g at 13.5 g a spoon is 80 spoons.

The answer is the spoons. ``check`` scoops until done."""

from fractions import Fraction

PARAMS = {'kg': (108, 100), 'spoon': (27, 2)}
ANSWER = 80
VARIANTS = [{'spoon': (12, 1)}, {'kg': (2, 1)}, {'spoon': (15, 1)}]


def solve(kg=(108, 100), spoon=(27, 2)):
    import math
    return math.ceil(Fraction(kg[0] * 1000, kg[1]) / Fraction(*spoon))


def check(kg=(108, 100), spoon=(27, 2)):
    left, n = Fraction(kg[0] * 1000, kg[1]), 0
    while left > 0:
        left -= Fraction(*spoon)
        n += 1
    return n
