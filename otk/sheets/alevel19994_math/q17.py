"""ข้อ 17 — The pairs 1 + 12 to 6 + 7 make 13: 6 of the C(20, 2) = 190 pairs, or 3/95.

``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'tickets': 20, 'total': 13}
ANSWER = Fraction(3, 95)
VARIANTS = [{'total': 10}, {'tickets': 15}, {'tickets': 12, 'total': 18}]


def solve(tickets=20, total=13):
    low = max(1, total - tickets)
    return Fraction((total - 1) // 2 - low + 1, comb(tickets, 2))


def check(tickets=20, total=13):
    pairs = list(combinations(range(1, tickets + 1), 2))
    return Fraction(sum(a + b == total for a, b in pairs), len(pairs))
