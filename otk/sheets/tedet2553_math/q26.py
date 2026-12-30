"""ข้อ 26 — For each x there are 4(10 − x) numbers prime to 10 below 100.

``check`` tests every pair with exact fractions; h is the bound 100 of y."""
from fractions import Fraction

PARAMS = {'h': 100}
ANSWER = 180
VARIANTS = [{'h': 20}]


def solve(h=100):
    return sum(1 for x in range(1, 10) for u in range(10 * x + 1, min(99, 10 * x + h) + 1) if u % 2 and u % 5)


def check(h=100):
    return sum(10 * x + y < 100 and Fraction(10 * x + y, 100).denominator == 100 for x in range(1, 10) for y in range(1, h + 1))

