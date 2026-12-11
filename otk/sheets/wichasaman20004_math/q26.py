"""ข้อ 26 — pairs two apart among −3 … 3: (−3, −1), (−2, 0), (−1, 1), (0, 2), (1, 3), so 5 of C(7, 2) = 21.

The answer is P(|m − n| = g) for two different digits from lo … hi. ``check`` lists every pair."""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'lo': -3, 'hi': 3, 'g': 2}
ANSWER = Fraction(5, 21)
VARIANTS = [{'g': 1}, {'lo': 0, 'hi': 9, 'g': 3}, {'g': 6}]


def solve(lo=-3, hi=3, g=2):
    n = hi - lo + 1
    return Fraction(max(0, n - g), comb(n, 2))


def check(lo=-3, hi=3, g=2):
    pairs = list(combinations(range(lo, hi + 1), 2))
    return Fraction(sum(1 for m, n in pairs if abs(m - n) == g), len(pairs))
