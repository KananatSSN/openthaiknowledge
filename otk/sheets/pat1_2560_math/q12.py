"""ข้อ 12 — 3 + 6 = 9 pairs have an even sum. Of the 12 with an odd sum, none is 0 and half are positive: 6. So 15/21 = 5/7.

The cards run from −n to n. ``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 3}
ANSWER = Fraction(5, 7)
VARIANTS = [{'n': 4}, {'n': 5}, {'n': 2}]


def solve(n):
    even = 2 * (n // 2) + 1
    odd = 2 * n + 1 - even
    return Fraction(comb(even, 2) + comb(odd, 2) + even * odd // 2, comb(2 * n + 1, 2))


def check(n):
    pairs = list(combinations(range(-n, n + 1), 2))
    return Fraction(sum((a + b) % 2 == 0 or a + b > 0 for a, b in pairs), len(pairs))
