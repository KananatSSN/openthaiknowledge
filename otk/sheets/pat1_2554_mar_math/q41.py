"""ข้อ 41 — putting 1 − x for x and solving gives f(x) = 1 − x, so each of the 30 terms is 1.

``lo`` and ``hi`` are the 25 and 54. ``check`` solves the two equations at each x."""
from fractions import Fraction

PARAMS = {'lo': 25, 'hi': 54}
ANSWER = 30
VARIANTS = [{'lo': 1}, {'hi': 25}, {'lo': -5, 'hi': 5}]


def solve(lo, hi):
    return hi - lo + 1


def check(lo, hi):
    total = 0
    for x in range(lo, hi + 1):
        y = 1 - x
        # x·F + G = 2x − x² and F + y·G = 2y − y²
        total += x + Fraction((2 * x - x * x) * y - (2 * y - y * y), x * y - 1)
    return total
