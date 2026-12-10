"""ข้อ 2.10 — n tables in a row seat 6n + 2; 34 people need 6n + 2 ≥ 34, so 6 tables.

The answer is the fewest tables. ``check`` adds tables one at a time."""

from fractions import Fraction

PARAMS = {'guests': 34, 'side': 3, 'end': 1}
ANSWER = 6
VARIANTS = [{'guests': 50}, {'side': 2}, {'guests': 20, 'end': 2}]


def solve(guests=34, side=3, end=1):
    import math
    return math.ceil(Fraction(guests - 2 * end, 2 * side))


def check(guests=34, side=3, end=1):
    n = 1
    while 2 * side * n + 2 * end < guests:
        n += 1
    return n
