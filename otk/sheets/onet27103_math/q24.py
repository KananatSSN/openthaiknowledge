"""ข้อ 24 — Five sets have difference 1 (1234 to 5678) and two have difference 2 (1357, 2468): 7/70 = 0.1.

``check`` lists the 70 sets."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 8, 'k': 4}
ANSWER = 0.1
VARIANTS = [{'n': 10}, {'k': 3}, {'n': 12, 'k': 5}]


def solve(n=8, k=4):
    ways, d = 0, 1
    while n - (k - 1) * d > 0:
        ways, d = ways + n - (k - 1) * d, d + 1
    return Fraction(ways, comb(n, k))


def check(n=8, k=4):
    sets = list(combinations(range(1, n + 1), k))
    return Fraction(sum(len({b - a for a, b in zip(s, s[1:])}) == 1 for s in sets), len(sets))
