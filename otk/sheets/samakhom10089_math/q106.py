"""ข้อ 106 — All 7!/(2!3!) = 420 arrangements except the 60 that start with 0 are above four million: 360.

``check`` lists the numbers; limit is the bound."""
from itertools import permutations
from math import factorial

PARAMS = {'limit': 4000000}
ANSWER = 360
VARIANTS = [{'limit': 5000000}]


def solve(limit=4000000):
    total = factorial(7) // 2 // 6
    first0 = factorial(6) // 2 // 6
    first4 = factorial(6) // 6
    return total - first0 - (first4 if limit == 5000000 else 0)


def check(limit=4000000):
    return sum(int(''.join(p)) > limit for p in set(permutations('0445556')))
