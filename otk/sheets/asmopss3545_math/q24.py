"""ข้อ 24 — Two bars among eight places: C(8, 2) = 28.

``check`` lists the solutions."""
from math import comb

PARAMS = {'s': 6}
ANSWER = 28
VARIANTS = [{'s': 5}]


def solve(s=6):
    return comb(s + 2, 2)


def check(s=6):
    r = range(s + 1)
    return sum(a + b + c == s for a in r for b in r for c in r)
