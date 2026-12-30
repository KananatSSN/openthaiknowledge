"""ข้อ 23 — 4, 5, 3, 6, 1, 7, 2.

``check`` tries all ways; s lists the sums clockwise from A."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'s': (9, 8, 9, 7, 8, 9, 6)}
ANSWER = 4
VARIANTS = [{'s': (9, 7, 8, 9, 6, 9, 8)}]


def solve(s=(9, 8, 9, 7, 8, 9, 6)):
    return Fraction(sum(s[::2]) - sum(s[1::2]), 2)


def check(s=(9, 8, 9, 7, 8, 9, 6)):
    good = [t[0] for t in permutations(range(1, 8)) if all(t[k] + t[(k + 1) % 7] == s[k] for k in range(7))]
    return good[0] if len(good) == 1 else None

