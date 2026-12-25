"""ข้อ 8 — a common difference d leaves 15 − 3d starting numbers: 12 + 9 + 6 + 3 = 30 of the C(15, 4) = 1365 sets, 2/91.

``size`` members are taken from 1, …, n. ``check`` lists the sets."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 15, 'size': 4}
ANSWER = Fraction(2, 91)
VARIANTS = [{'n': 10}, {'size': 3}, {'n': 12, 'size': 5}]


def solve(n, size):
    return Fraction(sum(n - (size - 1) * d for d in range(1, (n - 1) // (size - 1) + 1)), comb(n, size))


def check(n, size):
    sets = list(combinations(range(1, n + 1), size))
    return Fraction(sum(len({b - a for a, b in zip(s, s[1:])}) == 1 for s in sets), len(sets))
