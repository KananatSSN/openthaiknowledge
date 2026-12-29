"""ข้อ 20 — Take away codes with no odd digit (125) and with none above 3 (64), add back the 8 with neither: 819 of 1,000.

``check`` lists the 1,000 codes."""
from fractions import Fraction
from itertools import product

PARAMS = {'above': 3}
ANSWER = 0.819
VARIANTS = [{'above': 4}, {'above': 5}, {'above': 7}]


def solve(above=3):
    small, small_even = above + 1, above // 2 + 1
    return 1 - Fraction(5 ** 3 + small ** 3 - small_even ** 3, 1000)


def check(above=3):
    wins = sum(any(d % 2 for d in c) and any(d > above for d in c) for c in product(range(10), repeat=3))
    return Fraction(wins, 1000)
