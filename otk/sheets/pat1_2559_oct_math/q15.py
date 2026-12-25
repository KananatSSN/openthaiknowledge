"""ข้อ 15 — blue is twice red, 8 balls. Two alike: (6 + 28)/66 = 17/33.

``red`` balls and ``ratio`` times as many blue. ``check`` lists the pairs of numbered balls."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'red': 4, 'ratio': 2}
ANSWER = Fraction(17, 33)
VARIANTS = [{'red': 3}, {'ratio': 3}, {'red': 5, 'ratio': 1}]


def solve(red, ratio):
    n, b = red * (1 + ratio), red * ratio
    return 1 - Fraction(2 * red * b, n * (n - 1))


def check(red, ratio):
    balls = ['r'] * red + ['b'] * (red * ratio)
    pairs = list(combinations(balls, 2))
    return Fraction(sum(x == y for x, y in pairs), len(pairs))
