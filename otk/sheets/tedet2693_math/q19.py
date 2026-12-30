"""ข้อ 19 — 24.09 and 8.77 lie between 24, 25 and 8, 9.

``check`` tries the whole numbers; w is the first whole number."""
from fractions import Fraction
from math import ceil, floor

PARAMS = {'w': 15}
ANSWER = 66
VARIANTS = [{'w': 16}]


def solve(w=15):
    x = w + Fraction(3, 8) + 8 + Fraction(5, 7)
    y = 21 + Fraction(2, 11) - 12 - Fraction(5, 12)
    return floor(x) + ceil(x) + floor(y) + ceil(y)


def check(w=15):
    x = (56 * (w + 8) + 21 + 40, 56)
    y = (132 * (21 - 12) + 24 - 55, 132)
    total = 0
    for a, b in (x, y):
        total += max(n for n in range(1, 99) if n * b < a) + min(n for n in range(1, 99) if n * b > a)
    return total

