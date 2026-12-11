"""ข้อ 7 — 6 of the 10 have group A, so 4 do not: C(4, 2)/C(10, 2) = 6/45 = 2/15.

The answer is P(both drawn lack group A). ``check`` lists every pair."""

from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'pct': 60, 'k': 2}
ANSWER = Fraction(2, 15)
VARIANTS = [{'pct': 30}, {'n': 20, 'k': 3}, {'n': 8, 'pct': 25, 'k': 2}]


def solve(n=10, pct=60, k=2):
    others = n - n * pct // 100
    return Fraction(comb(others, k), comb(n, k))


def check(n=10, pct=60, k=2):
    a_count = n * pct // 100
    people = ['A'] * a_count + ['x'] * (n - a_count)
    groups = list(combinations(range(n), k))
    return Fraction(sum(1 for g in groups if all(people[i] != 'A' for i in g)), len(groups))
