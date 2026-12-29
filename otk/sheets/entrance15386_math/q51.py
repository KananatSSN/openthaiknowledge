"""ข้อ 51 — 1 + 4 + 5 and 2 + 3 + 5: 2/120.

``check`` lists the hands."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'total': 10}
ANSWER = F(1, 60)
VARIANTS = [{'total': 9}, {'total': 12}]


def solve(total=10):
    ways = sum(a < b < total - a - b <= 5 for a in range(1, 6) for b in range(1, 6))
    return F(ways, comb(10, 3))


def check(total=10):
    hands = list(combinations(range(1, 11), 3))
    return F(sum(sum(h) == total and max(h) <= 5 for h in hands), len(hands))
